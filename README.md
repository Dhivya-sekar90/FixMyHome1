<<<<<<< HEAD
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

The password is hashed before being stored in SQLite. This initial credential is included because the project owner requested it. Change it after first login before using the application beyond local testing. Do not publish this ZIP/repository with a real password. For a different initial admin credential, set `ADMIN_EMAIL` and `ADMIN_PASSWORD` environment variables before the first run.

## Booking workflow
1. Register a normal User account and log in using User Login.
2. Select AC Service (or another service) and submit the booking.
3. Log out, then use the Admin Login option with the initial admin credentials.
4. In Admin Dashboard, click Approve on the Pending booking.
5. Add a technician under Team Management (name, phone, specialty).
6. Select that technician in the booking row and click Assign. The booking becomes Assigned.
7. Use the status selector to change it to In Progress or Completed.
8. User can see status and assigned technician contact details in My Bookings.

## Database
`fixmyhome.db` is created beside `app.py`. Back it up before deleting or replacing it. If the app already had an older database schema, back up and remove the old local `fixmyhome.db` once before first running this version so the new schema is created cleanly.

## Security notes
This is a local/student project starter, not production-hardened. Before deployment: set a strong random `SECRET_KEY`, replace the initial admin password, add CSRF protection, configure HTTPS, validate booking dates and phone numbers server-side, and use a production WSGI server with debug disabled. Do not commit `.env` or database files.
=======
# FixMyHome1
>>>>>>> origin/Dhivya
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

## User Workflow

- Users can register and log in.
- Users can browse available home services.
- Users can submit service booking requests.
- Users can view their booking history.
- Users can track booking status.
- Users can view assigned technician details.

## Available Home Services

FixMyHome provides the following home services:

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

## Security Features

- Passwords are stored securely using password hashing.
- User sessions are managed through authentication.
- Admin and User access are separated.
- Protected pages require authentication.
- User inputs are validated before processing.