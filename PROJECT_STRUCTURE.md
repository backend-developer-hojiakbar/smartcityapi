# SmartCity Backend Project Structure

## Overview

This document describes the complete file structure and organization of the SmartCity Django REST Framework backend.

## Root Directory

```
backend/
├── manage.py
├── requirements.txt
├── README.md
├── SUMMARY.md
├── HOW_TO_USE_BACKEND.md
├── PROJECT_STRUCTURE.md
├── db.sqlite3
├── smartcity_backend/
└── smartcity_api/
```

## Main Project Directory (`smartcity_backend/`)

```
smartcity_backend/
├── __init__.py
├── settings.py          # Django settings configuration
├── urls.py             # Main URL routing
├── wsgi.py             # WSGI deployment configuration
└── asgi.py             # ASGI deployment configuration
```

### Key Settings (`settings.py`)

- Configured for Uzbekistan timezone (Asia/Tashkent)
- Django REST Framework with JWT authentication
- CORS settings for frontend integration
- SQLite database for development
- Pagination and filtering enabled

### Main URLs (`urls.py`)

- Admin interface at `/admin/`
- API endpoints at `/api/`
- JWT token endpoints at `/api/token/` and `/api/token/refresh/`

## Main Application Directory (`smartcity_api/`)

```
smartcity_api/
├── __init__.py
├── admin.py            # Django admin registrations
├── apps.py             # Application configuration
├── models.py           # Data models (25 comprehensive models)
├── serializers.py      # DRF serializers for JSON conversion
├── views.py            # ViewSets and custom views
├── urls.py             # API endpoint routing
├── tests.py            # Test cases (to be implemented)
└── management/
    └── commands/
        └── populate_data.py  # Sample data generation command
```

### Models (`models.py`)

25 comprehensive data models covering all smart city domains:

1. **Core Models**: Region, District, Organization, UserProfile
2. **Device Models**: DeviceHealth, Coordinate
3. **Environmental Sensors**: MoistureSensor, AirSensor
4. **Security Systems**: SOSColumn, EcoViolation
5. **Waste Management**: WasteBin, Truck, TruckTask
6. **Facility Management**: Facility, Boiler, Room
7. **Transportation**: Bus
8. **Call Center**: CallRequest, CallRequestTimeline
9. **Construction**: ConstructionSite, ConstructionMission, ConstructionHistory
10. **Utilities**: UtilityNode
11. **Reporting**: ReportEntry
12. **Notifications**: Notification

### Serializers (`serializers.py`)

- Comprehensive serializers for all models
- Nested serializers for related data
- Proper field selection for efficient data transfer

### Views (`views.py`)

- ViewSets for all models with CRUD operations
- Filtering, searching, and ordering capabilities
- Custom endpoints for dashboard statistics and notifications
- Proper pagination for large datasets

### URLs (`urls.py`)

- Automatic routing for all ViewSets
- Custom endpoints for specialized functionality
- Consistent naming conventions

### Admin (`admin.py`)

- Registration of all models in Django admin
- Full CRUD operations through web interface

### Management Commands (`management/commands/populate_data.py`)

- Sample data generation for all models
- Realistic test data with proper relationships
- Helpful for development and demonstration

## Migrations (`smartcity_api/migrations/`)

- `0001_initial.py` - Complete initial migration for all models
- Generated automatically by Django

## Database

- `db.sqlite3` - SQLite database file (development only)
- Contains all tables for the 25 models
- Populated with sample data from `populate_data` command

## Documentation

1. `README.md` - Basic setup and usage instructions
2. `SUMMARY.md` - Comprehensive implementation summary
3. `HOW_TO_USE_BACKEND.md` - Detailed usage guide
4. `PROJECT_STRUCTURE.md` - This document

## Requirements (`requirements.txt`)

- Django 5.2.8+
- Django REST Framework 3.15.2+
- django-cors-headers 4.3.1+
- django-filter 24.2+
- djangorestframework-simplejwt 5.3.1+

## Key Features

### Authentication
- JWT token-based authentication
- Role-based access control
- Secure password storage

### API Design
- RESTful principles
- Standard CRUD operations
- Filtering, searching, and ordering
- Pagination for large datasets
- Proper HTTP status codes

### Data Models
- Comprehensive coverage of smart city domains
- Proper relationships between entities
- Validation and constraints
- Efficient database design

### Administration
- Full Django admin interface
- Easy data management
- User and permission management

### Extensibility
- Modular design
- Easy to add new models and endpoints
- Well-documented code structure

## Usage Examples

### Starting the Server
```bash
python manage.py runserver
```

### Creating Sample Data
```bash
python manage.py populate_data
```

### Accessing the API
1. Get JWT token
2. Use token in Authorization header
3. Access endpoints at `/api/`

### Admin Interface
Available at `/admin/` with superuser credentials

## Development Workflow

1. Modify models in `models.py`
2. Create migrations with `python manage.py makemigrations`
3. Apply migrations with `python manage.py migrate`
4. Update serializers if model changes affect API
5. Update views if new functionality is needed
6. Register new models in admin if needed
7. Test changes through API or admin interface

## Deployment Considerations

- Replace SQLite with PostgreSQL for production
- Set proper SECRET_KEY in environment variables
- Configure ALLOWED_HOSTS for production domains
- Use a proper web server (nginx, Apache) with WSGI
- Set DEBUG=False for production
- Implement proper logging
- Add SSL/HTTPS support
- Configure static file serving