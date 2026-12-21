# FixMyHome — Full Flask Project

## Features
- Two login types: User and Admin (role is checked on the server).
- Customer registration creates User accounts only.
- User can browse services, submit bookings and track approval/status.
- Admin can view every booking, approve pending requests, add technicians, assign a technician, and update progress.
- Assigned technician name and phone appear in the customer's booking dashboard.
- SQLite database is created automatically.

## Run on Windows
```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
py -m pip install -r requirements.txt
py app.py
```

Open http://127.0.0.1:5000

## Initial Admin Login
- Login type: Admin
- Email: dhivya7383@gmail.com
- Initial password: Dhivya@7383

The password is hashed before being stored in SQLite. Change the initial credential after first login before using the application beyond local testing.

## Booking Workflow
1. Register a normal User account and log in using User Login.
2. Select AC Service (or another service) and submit the booking.
3. Log out, then use Admin Login.
4. In Admin Dashboard, approve the pending booking.
5. Add a technician under Team Management.
6. Assign a technician to the booking.
7. Update status to In Progress or Completed.
8. User can see status and technician contact details in My Bookings.

## Database
`fixmyhome.db` is created beside `app.py`. Back it up before deleting or replacing it.

## Security Notes
This is a local/student project starter, not production-hardened. Before deployment, set a strong SECRET_KEY, replace the initial admin password, add CSRF protection, configure HTTPS, validate booking data server-side, and use a production WSGI server with debug disabled. Do not commit `.env` or database files.

## Application Validation
- User input validation is handled.
- Booking details are checked before submission.
- Required fields are validated.
- Invalid inputs are handled with appropriate messages.

## Admin Workflow
- Admin can log in using admin credentials.
- Admin can view all service bookings.
- Admin can approve pending bookings.
- Admin can add and manage technicians.
- Admin can assign technicians to bookings.
- Admin can update booking status.

## Project Features
- User Registration and Login
- Service Booking
- Admin Dashboard
- Service Management
- User-Friendly Interface
- Error Handling with 404 Page

## User Workflow
- Users can register and log in.
- Users can browse available home services.
- Users can submit service booking requests.
- Users can view their booking history.
- Users can track booking status.
- Users can view assigned technician details.

## Available Home Services
- Plumbing Services
- Electrical Services
- Home Cleaning
- AC Repair and Service
- Painting Services
- Carpentry Services

## Booking Status Details
- Pending: Booking request is waiting for admin approval.
- Approved: Admin has approved the booking.
- Assigned: A technician has been assigned.
- In Progress: Service work has started.
- Completed: Service has been completed.
- Cancelled: Booking has been cancelled.

## Technology Stack
- Frontend: HTML, CSS, JavaScript
- Backend: Python Flask
- Database: SQLite
- Version Control: Git and GitHub


## Project Modules

1. User Authentication
2. Service Browsing
3. Service Booking
4. User Dashboard
5. Admin Dashboard
6. Technician Management
7. Booking Status Tracking

## System Requirements

- Operating System: Windows 10/11 or Linux
- Python 3.10 or above
- Flask Framework
- SQLite Database
- Visual Studio Code
- Git
- Modern Web Browser


## Installation and Setup

1. Clone the FixMyHome repository.
2. Navigate to the project directory.
3. Create a Python virtual environment.
4. Activate the virtual environment.
5. Install the required dependencies.
6. Start the Flask application.
7. Open the application in a web browser.



- Passwords are stored securely using password hashing.
- User sessions are managed through authentication.
- Admin and User access are separated.
- Protected pages require authentication.
- User inputs are validated before processing.


## Installation Requirements
- Python 3.10 or above
- Flask framework
- SQLite database
- Web browser

## Setup Instructions
1. Install Python.
2. Install project dependencies using pip.
3. Run the Flask application.
4. Open the application in your browser.




## Browser Access
- Open a modern web browser.
- Enter http://127.0.0.1:5000 in the address bar.
- Register a new user account to access home services.
- Use the admin login to manage bookings.
- Make sure the Flask server is running.
 main

## Support
- For booking issues, contact the administrator.
- Users should provide valid contact details.
- Check booking status in the My Bookings dashboard.
- Contact the admin for technician assignment queries.

Ashwini-PR6
## Project Structure
- app.py: Main Flask application.
- templates/: HTML pages.
- static/css/: Stylesheets.
- static/js/: JavaScript files.
- requirements.txt: Python dependencies.
- fixmyhome.db: SQLite database.
- main

## Project Setup
1. Install Python on your system.
2. Clone the FixMyHome repository.
3. Install the required packages using requirements.txt.
4. Configure the database.
5. Run the Flask application using python app.py.

## Technology Stack
- Python: Backend programming language.
- Flask: Web application framework.
- HTML: Page structure.
- CSS: Page styling.
- JavaScript: Client-side interactions.
- SQLite: Database management.
