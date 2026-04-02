# Metro Manager

Metro Manager is a full-stack web application built with Django that manages the operations of a metro transit network. It covers the full lifecycle of metro management — from station and vehicle scheduling to client subscriptions, employee administration, and complaint handling — through a set of focused, independently maintained modules.

## What It Does

The application is split into eight Django apps, each owning a distinct area of the system:

**Client management** handles user registration and authentication using a custom user model that extends Django's `AbstractUser`. Clients register with email, phone, and address details, and log in using their email address. The module also provides single-trip ticket generation with PDF export.

**Subscription management** lets clients browse, purchase, and manage metro subscriptions (monthly, annual, or student). On purchase, a QR code is automatically generated and a confirmation email is sent. Clients can enable auto-renewal, leave ratings and reviews, and track days remaining until expiry.

**Station management** maintains the registry of metro stations with their geographic coordinates, operational status, and type. Every modification to a station record is logged in an audit trail that captures the action, the responsible user, the timestamp, and a snapshot of the previous data. Station history can be exported to a formatted PDF, and station locations are exposed as a JSON endpoint for map rendering.

**Metro vehicle management** tracks individual trains, their assigned routes, departure and arrival stations, operating schedules, and functional status. Users can rate metro vehicles, and an admin statistics view shows the distribution of functional vs. non-functional trains.

**Journey management** handles route definitions — departure and arrival stations, journey duration, price, and status through a lifecycle of planned, in progress, completed, or cancelled.

**Personnel management** manages employee records that extend the base client model with role-specific fields: position (driver or conductor), employment status, assigned metro vehicle, and hire date. Employee leave is handled by a dedicated module.

**Leave management** lets employees submit leave requests with a type (annual, sick, maternity, paternity, or other), duration, and reason. Requests are validated to prevent overlaps and enforce a maximum duration. Managers can review all requests through a staff-only view, and approved or rejected leaves can produce a PDF attestation.

**Complaint management** allows clients to report issues such as delays, accidents, roadblocks, or track obstructions, optionally attaching a photo. Complaints follow a status flow from pending to resolved, and clients can filter and search their own complaint history. Administrators can respond directly from the admin panel, and a satisfaction rating can be submitted after resolution.

## Technology Stack

- **Django 4.2** with SQLite as the default database (MySQL configuration is available and commented out in settings for production use)
- **Jazzmin** for an enhanced Django admin dashboard with custom branding and navigation
- **ReportLab** for PDF generation across tickets, leave attestations, and station history reports
- **qrcode** and **Pillow** for QR code generation and image handling
- **Plotly** for interactive analytics charts in the admin interface
- **django-widget-tweaks** for flexible form rendering in templates
- **Bootstrap 5** for the client-facing UI

## Getting Started

```bash
python -m venv venv
source venv/bin/activate
pip install django==4.2.16 django-jazzmin django-widget-tweaks pillow qrcode reportlab plotly
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

The admin panel is available at `http://localhost:8000/admin/`. The custom Jazzmin dashboard groups all modules under a "Metro Tracker" branding with a sidebar navigation.

## Project Conventions

- Branch names follow the pattern `<module_name>_<sprint_id>`
- Each contributor works only within their assigned module when committing or pushing
- Changes affecting shared directories or other modules require prior agreement

## Notes for Production

Before deploying, set `DEBUG = False`, rotate `SECRET_KEY`, configure `ALLOWED_HOSTS`, switch the database to MySQL, and update the email backend settings. The `MEDIA_URL` and `MEDIA_ROOT` settings should also be configured to serve uploaded files properly.
