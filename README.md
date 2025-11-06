# Women's Safety Monitor - College Incident Reporting System

A Django-based community reporting and monitoring tool for women's safety in colleges and universities.

## Features

- **Report Incidents**: Submit safety incident reports with location, date/time, type, and description
- **View Incidents**: Public page showing all reported incidents with their current status and actions taken
- **Admin Dashboard**: Secure login for administrators to manage incidents
- **Update Status**: Admins can update incident status (Pending/Under Review/Resolved) and document actions taken
- **Real-time Updates**: Any changes made by admin automatically reflect on the public incident viewing page

## Technology Stack

- **Backend**: Django 5.2.8
- **Database**: SQLite (built-in)
- **Frontend**: Bootstrap 5
- **Authentication**: Django's built-in authentication system

## Setup Instructions

### 1. The application is already running!
The Django development server is running at port 5000.

### 2. Create an Admin User (First Time Only)

To access the admin dashboard, you need to create a superuser account. Run this command in the Shell:

```bash
python manage.py createsuperuser
```

Follow the prompts to set:
- Username (e.g., admin)
- Email (optional, you can press Enter to skip)
- Password (enter twice)

### 3. Access the Application

- **Home Page**: Click the webview to see the home page
- **Report Incident**: Click "Report Now" to submit a new incident
- **View Incidents**: Click "View All" to see all reported incidents
- **Admin Login**: Click "Admin Login" in the navigation and use the credentials you created

## How to Use

### For Students (Reporting):
1. Click on "Report Incident" from the home page
2. Fill in the incident details:
   - Select incident type (Harassment, Stalking, etc.)
   - Enter location (e.g., "Library Building, 2nd Floor")
   - Select date and time of incident
   - Provide detailed description
3. Click "Submit Report"
4. View all incidents and their status on "View Incidents" page

### For Administrators:
1. Click "Admin Login" and enter your credentials
2. View all incidents in the Admin Dashboard
3. Click "Update Status/Action" on any incident
4. Update the status (Pending → Under Review → Resolved)
5. Add details about actions taken (e.g., "Security notified, CCTV footage reviewed, counseling provided")
6. The updates will immediately show on the public "View Incidents" page

## Database

The project uses SQLite database (`db.sqlite3`) which is perfect for a college project. All data is stored locally.

## Project Structure

```
safety_monitor/           # Django project settings
incidents/               # Main application
  ├── models.py          # Database model for Incident
  ├── views.py           # All view functions
  ├── forms.py           # Forms for reporting and updating incidents
  ├── urls.py            # URL routing
  └── templates/         # HTML templates with Bootstrap styling
manage.py                # Django management script
```

## Incident Model Fields

- **incident_type**: Type of incident (Harassment, Stalking, etc.)
- **location**: Where the incident occurred
- **date_time**: When the incident occurred
- **description**: Detailed description of the incident
- **status**: Current status (Pending, Under Review, Resolved)
- **action_taken**: Actions taken by administrators (visible to everyone)
- **created_at**: When the report was submitted
- **updated_at**: Last time the incident was updated

## Notes for Your College Project

This is designed to be a beginner-friendly Django project:
- Simple, clean code structure
- Uses Django's built-in features (authentication, forms, admin)
- Bootstrap for professional-looking UI without complex CSS
- SQLite database (no additional database setup needed)
- All core features are functional and ready to demonstrate
