import os, sqlite3
from functools import wraps
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for, flash, session, abort
from werkzeug.security import generate_password_hash, check_password_hash

BASE = Path(__file__).resolve().parent
DB = BASE / "fixmyhome.db"
app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY", "change-this-development-secret-key")

def connect():
    con = sqlite3.connect(DB)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA foreign_keys = ON")
    return con

def init_db():
    with connect() as db:
        db.executescript("""
        CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL, email TEXT NOT NULL UNIQUE,
            password_hash TEXT NOT NULL, role TEXT NOT NULL DEFAULT 'user'
        );
        CREATE TABLE IF NOT EXISTS services(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE, description TEXT NOT NULL DEFAULT '',
            price TEXT NOT NULL DEFAULT 'On inspection'
        );
        CREATE TABLE IF NOT EXISTS technicians(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL, phone TEXT NOT NULL,
            specialty TEXT NOT NULL, active INTEGER NOT NULL DEFAULT 1
        );
        CREATE TABLE IF NOT EXISTS bookings(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL REFERENCES users(id),
            service_id INTEGER NOT NULL REFERENCES services(id),
            booking_date TEXT NOT NULL, booking_time TEXT NOT NULL,
            address TEXT NOT NULL, notes TEXT DEFAULT '',
            status TEXT NOT NULL DEFAULT 'Pending',
            technician_id INTEGER REFERENCES technicians(id),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        """)
        starter = [
            ("Plumbing", "Leaks, taps, pipes and bathroom repairs", "On inspection"),
            ("Electrical", "Switches, wiring, fans and electrical repairs", "On inspection"),
            ("Home Cleaning", "Deep cleaning for rooms and kitchens", "From ₹999"),
            ("AC Service", "AC cleaning, maintenance and repair", "From ₹499"),
            ("Painting", "Interior and exterior painting", "On inspection"),
            ("Carpentry", "Furniture, doors and wood repairs", "On inspection")
        ]
        for item in starter:
            db.execute("INSERT OR IGNORE INTO services(name,description,price) VALUES(?,?,?)", item)

        # Create the single initial administrator. Password is stored as a hash.
        admin_email = os.environ.get("ADMIN_EMAIL", "dhivya7383@gmail.com").strip().lower()
        admin_password = os.environ.get("ADMIN_PASSWORD", "Dhivya@7383")
        existing = db.execute("SELECT id FROM users WHERE email=?", (admin_email,)).fetchone()
        if not existing:
            db.execute(
                "INSERT INTO users(name,email,password_hash,role) VALUES(?,?,?,?)",
                ("FixMyHome Admin", admin_email, generate_password_hash(admin_password), "admin")
            )

def login_required(fn):
    @wraps(fn)
    def wrapped(*args, **kwargs):
        if "user_id" not in session:
            flash("Please log in to continue.", "warning")
            return redirect(url_for("login"))
        return fn(*args, **kwargs)
    return wrapped

def role_required(role):
    def decorator(fn):
        @wraps(fn)
        def wrapped(*args, **kwargs):
            if "user_id" not in session:
                return redirect(url_for("login"))
            if session.get("role") != role:
                abort(403)
            return fn(*args, **kwargs)
        return wrapped
    return decorator

@app.context_processor
def inject_user():
    return {"current_user": session.get("name"), "current_role": session.get("role")}

@app.route("/")
def home():
    with connect() as db:
        services = db.execute("SELECT * FROM services ORDER BY id").fetchall()
    return render_template("index.html", services=services)

@app.route("/services")
def services():
    with connect() as db:
        rows = db.execute("SELECT * FROM services ORDER BY name").fetchall()
    return render_template("services.html", services=rows)

@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        if not name or not email or len(password) < 8:
            flash("Enter your name, email and a password with at least 8 characters.", "error")
            return render_template("auth.html", mode="register")
        try:
            with connect() as db:
                db.execute("INSERT INTO users(name,email,password_hash,role) VALUES(?,?,?, 'user')",
                           (name, email, generate_password_hash(password)))
            flash("Account created. Please log in.", "success")
            return redirect(url_for("login"))
        except sqlite3.IntegrityError:
            flash("That email is already registered.", "error")
    return render_template("auth.html", mode="register")

@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        password = request.form.get("password", "")
        chosen_role = request.form.get("login_role", "user")
        if chosen_role not in ("user", "admin"):
            flash("Choose a valid login type.", "error")
            return redirect(url_for("login"))
        with connect() as db:
            user = db.execute("SELECT * FROM users WHERE email=?", (email,)).fetchone()
        if not user or not check_password_hash(user["password_hash"], password):
            flash("Email or password is incorrect.", "error")
        elif user["role"] != chosen_role:
            flash("This account does not have the selected login access.", "error")
        else:
            session.clear()
            session.update(user_id=user["id"], name=user["name"], role=user["role"])
            return redirect(url_for("admin_dashboard" if user["role"] == "admin" else "dashboard"))
    return render_template("auth.html", mode="login")

@app.route("/logout")
def logout():
    session.clear()
    flash("You have been logged out.", "success")
    return redirect(url_for("home"))

@app.route("/book/<int:service_id>", methods=["GET", "POST"])
@login_required
@role_required("user")
def book(service_id):
    with connect() as db:
        service = db.execute("SELECT * FROM services WHERE id=?", (service_id,)).fetchone()
        if not service:
            abort(404)
        if request.method == "POST":
            date = request.form.get("booking_date", "")
            time = request.form.get("booking_time", "")
            address = request.form.get("address", "").strip()
            notes = request.form.get("notes", "").strip()
            if not date or not time or not address:
                flash("Please complete date, time and address.", "error")
            else:
                db.execute("""INSERT INTO bookings(user_id,service_id,booking_date,booking_time,address,notes)
                              VALUES(?,?,?,?,?,?)""",
                           (session["user_id"], service_id, date, time, address, notes))
                flash("Booking submitted. It is waiting for admin approval.", "success")
                return redirect(url_for("dashboard"))
    return render_template("book.html", service=service)

@app.route("/dashboard")
@login_required
@role_required("user")
def dashboard():
    with connect() as db:
        bookings = db.execute("""
            SELECT b.*, s.name AS service_name, t.name AS technician_name, t.phone AS technician_phone
            FROM bookings b JOIN services s ON s.id=b.service_id
            LEFT JOIN technicians t ON t.id=b.technician_id
            WHERE b.user_id=? ORDER BY b.created_at DESC
        """, (session["user_id"],)).fetchall()
    return render_template("dashboard.html", bookings=bookings)

@app.route("/admin")
@login_required
@role_required("admin")
def admin_dashboard():
    with connect() as db:
        bookings = db.execute("""
            SELECT b.*, u.name AS customer_name, u.email AS customer_email,
                   s.name AS service_name, t.name AS technician_name, t.phone AS technician_phone
            FROM bookings b JOIN users u ON u.id=b.user_id
            JOIN services s ON s.id=b.service_id
            LEFT JOIN technicians t ON t.id=b.technician_id
            ORDER BY CASE b.status WHEN 'Pending' THEN 0 ELSE 1 END, b.created_at DESC
        """).fetchall()
        techs = db.execute("SELECT * FROM technicians WHERE active=1 ORDER BY name").fetchall()
        counts = {
            "total": db.execute("SELECT COUNT(*) FROM bookings").fetchone()[0],
            "pending": db.execute("SELECT COUNT(*) FROM bookings WHERE status='Pending'").fetchone()[0],
            "approved": db.execute("SELECT COUNT(*) FROM bookings WHERE status='Approved'").fetchone()[0],
            "completed": db.execute("SELECT COUNT(*) FROM bookings WHERE status='Completed'").fetchone()[0]
        }
    return render_template("admin.html", bookings=bookings, technicians=techs, counts=counts)

@app.route("/admin/booking/<int:booking_id>/approve", methods=["POST"])
@login_required
@role_required("admin")
def approve_booking(booking_id):
    with connect() as db:
        row = db.execute("SELECT id,status FROM bookings WHERE id=?", (booking_id,)).fetchone()
        if not row:
            abort(404)
        if row["status"] == "Pending":
            db.execute("UPDATE bookings SET status='Approved' WHERE id=?", (booking_id,))
    flash("Booking approved.", "success")
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/booking/<int:booking_id>/assign", methods=["POST"])
@login_required
@role_required("admin")
def assign_technician(booking_id):
    technician_id = request.form.get("technician_id", type=int)
    with connect() as db:
        tech = db.execute("SELECT id FROM technicians WHERE id=? AND active=1", (technician_id,)).fetchone()
        booking = db.execute("SELECT id,status FROM bookings WHERE id=?", (booking_id,)).fetchone()
        if not booking or not tech:
            flash("Select a valid booking and active technician.", "error")
        elif booking["status"] == "Pending":
            flash("Approve the booking before assigning a technician.", "warning")
        else:
            db.execute("UPDATE bookings SET technician_id=?, status='Assigned' WHERE id=?",
                       (technician_id, booking_id))
            flash("Technician assigned successfully.", "success")
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/booking/<int:booking_id>/status", methods=["POST"])
@login_required
@role_required("admin")
def update_status(booking_id):
    status = request.form.get("status")
    allowed = {"Assigned", "In Progress", "Completed", "Cancelled"}
    if status not in allowed:
        abort(400)
    with connect() as db:
        db.execute("UPDATE bookings SET status=? WHERE id=?", (status, booking_id))
    flash("Booking status updated.", "success")
    return redirect(url_for("admin_dashboard"))

@app.route("/admin/technicians", methods=["POST"])
@login_required
@role_required("admin")
def add_technician():
    name = request.form.get("name", "").strip()
    phone = request.form.get("phone", "").strip()
    specialty = request.form.get("specialty", "").strip()
    if not all((name, phone, specialty)):
        flash("Fill all technician details.", "error")
    else:
        with connect() as db:
            db.execute("INSERT INTO technicians(name,phone,specialty) VALUES(?,?,?)",
                       (name, phone, specialty))
        flash("Technician added.", "success")
    return redirect(url_for("admin_dashboard") + "#technicians")

@app.errorhandler(403)
def forbidden(_):
    return render_template("404.html", message="You do not have permission to view this page."), 403

@app.errorhandler(404)
def not_found(_):
    return render_template("404.html", message="The page you requested could not be found."), 404

init_db()
if __name__ == "__main__":
    app.run(debug=True)
