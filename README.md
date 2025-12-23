# SmartCity Backend API

This is the Django REST Framework backend for the SmartCity project.

## Setup Instructions

1. Navigate to the backend directory:
   ```
   cd backend
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Run migrations:
   ```
   python manage.py migrate
   ```

4. Create a superuser:
   ```
   python manage.py createsuperuser
   ```

5. Populate sample data (optional):
   ```
   python manage.py populate_data
   ```

6. Start the development server:
   ```
   python manage.py runserver
   ```

## API Endpoints

All API endpoints are prefixed with `/api/`.

### Core Endpoints
- `GET /api/regions/` - List all regions
- `GET /api/districts/` - List all districts
- `GET /api/organizations/` - List all organizations

### Sensor Endpoints
- `GET /api/moisture-sensors/` - List all moisture sensors
- `GET /api/air-sensors/` - List all air quality sensors
- `GET /api/sos-columns/` - List all SOS columns

### Waste Management Endpoints
- `GET /api/waste-bins/` - List all waste bins
- `GET /api/trucks/` - List all trucks
- `GET /api/truck-tasks/` - List all truck tasks

### Facility Management Endpoints
- `GET /api/facilities/` - List all facilities

### Transport Endpoints
- `GET /api/buses/` - List all buses

### Call Center Endpoints
- `GET /api/call-requests/` - List all call requests

### Construction Endpoints
- `GET /api/construction-sites/` - List all construction sites

### Utility Endpoints
- `GET /api/utility-nodes/` - List all utility nodes

### Report Endpoints
- `GET /api/report-entries/` - List all report entries

### Notification Endpoints
- `GET /api/notifications/` - List all notifications

### Custom Endpoints
- `GET /api/dashboard-stats/` - Get dashboard statistics
- `GET /api/recent-notifications/` - Get recent notifications for the authenticated user

## Authentication

The API uses JWT authentication. To authenticate:

1. Obtain a token by sending a POST request to `/api/token/` with your username and password
2. Include the token in the Authorization header of subsequent requests:
   ```
   Authorization: Bearer <your_token>
   ```

## Admin Interface

The Django admin interface is available at `/admin/`. Log in with the superuser credentials you created during setup.

## Models

The backend includes comprehensive models for all aspects of the SmartCity system:

- Regions and Districts
- Organizations and User Profiles
- Device Health tracking
- Environmental sensors (Moisture, Air Quality)
- Security systems (SOS Columns)
- Waste Management (Bins, Trucks, Tasks)
- Facility Management (Buildings, Boilers, Rooms)
- Public Transportation (Buses)
- Call Center Requests
- Construction Site Monitoring
- Utility Network Management
- Reporting System
- Notification System

Each model is fully integrated with the Django admin interface and exposed through the REST API.