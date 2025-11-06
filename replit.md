# Women's Safety Monitor - Project Documentation

## Overview
A Django web application for reporting and monitoring women's safety incidents in colleges/universities. Built as a beginner-friendly college project with simple code and clean UI.

## Current State
- ✅ Django 5.2.8 project fully set up and running
- ✅ SQLite database configured and migrated
- ✅ Incident reporting system implemented
- ✅ Public incident viewing page with status and action taken display
- ✅ Admin authentication and dashboard
- ✅ Bootstrap 5 UI (simple and professional)
- ✅ All features working and tested

## Recent Changes (November 06, 2025)
- Created Django project structure (safety_monitor)
- Created incidents app with Incident model
- Implemented all views: home, report, view incidents, admin login, admin dashboard, update incident
- Created all HTML templates with Bootstrap styling
- Set up URL routing
- Configured workflow to run Django server on port 5000
- Added comprehensive README with setup instructions
- Fixed CSRF verification error by adding CSRF_TRUSTED_ORIGINS
- Added reporter information fields: name, gender, and student_id
- Updated all templates to display reporter information
- Database reset with fresh migrations

## Project Architecture

### Models (incidents/models.py)
- **Incident Model**: Stores all incident reports with fields:
  - Reporter info: name, gender, student_id
  - Incident details: type, location, date/time, description
  - Admin fields: status, action_taken
  - Timestamps: created_at, updated_at

### Views (incidents/views.py)
- `home`: Landing page
- `report_incident`: Form to submit new incidents
- `view_incidents`: Public page showing all incidents with status and actions
- `admin_login`: Custom admin login page
- `admin_dashboard`: Admin panel to view all incidents
- `update_incident`: Form for admins to update status and action taken
- `admin_logout`: Logout functionality

### Templates
All templates use Bootstrap 5 for styling:
- base.html: Base template with navigation
- home.html: Landing page with quick action cards
- report_incident.html: Incident reporting form
- view_incidents.html: Public incident listing with status badges
- admin_login.html: Admin authentication page
- admin_dashboard.html: Admin incident management panel
- update_incident.html: Form to update incident status and actions

## User Preferences
- Keep code simple for beginner-level college project
- Use SQLite database (no complex database setup)
- Bootstrap for UI (no custom CSS complexity)
- Clear, commented code where needed

## Dependencies
- Django 5.2.8
- Bootstrap 5 (via CDN)
- SQLite (built-in with Django)

## Next Steps (Future Enhancements)
- Add filtering for incidents by date, location, or status
- Email notifications when status changes
- Statistics dashboard showing incident trends
- User accounts for reporters to track their submissions
- File upload capability for evidence
