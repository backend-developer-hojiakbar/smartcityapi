# Importing Frontend Organizations to Backend Database

This document explains how to import organization data from your frontend localStorage to the Django backend database.

## Overview

The Django backend includes a management command and a standalone script that can import organization data from your frontend application to the backend database. This allows you to synchronize data between the frontend and backend systems.

## Methods

### 1. Django Management Command (Recommended)

The management command `import_frontend_orgs` is the preferred method for importing data:

```bash
cd backend
python manage.py import_frontend_orgs
```

This command will:
1. Create/update regions and districts
2. Import sample organizations
3. Create admin users for each organization
4. Ensure superadmin user exists with proper credentials

### 2. Standalone Script

The standalone script `import_orgs_from_frontend.py` can be run directly:

```bash
cd backend
python import_orgs_from_frontend.py
```

This script does the same as the management command but can be customized more easily.

## Credentials

After running either import method, you'll have the following users available:

1. **Super Admin**: 
   - Username: `superadmin`
   - Password: `superadmin123`

2. **Organization Admins**:
   - Username: `{organization_login}_admin`
   - Password: `12345`

## API Access

Once the data is imported, you can access it through the REST API:

1. Get a JWT token:
   ```bash
   curl -X POST http://127.0.0.1:8000/api/token/ \
     -H "Content-Type: application/json" \
     -d '{"username": "superadmin", "password": "superadmin123"}'
   ```

2. Use the token to access organization data:
   ```bash
   curl -X GET http://127.0.0.1:8000/api/organizations/ \
     -H "Authorization: Bearer YOUR_JWT_TOKEN_HERE"
   ```

## Customizing the Import

To import your actual frontend data:

1. Edit the `orgs_data` array in either:
   - `smartcity_api/management/commands/import_frontend_orgs.py`
   - `import_orgs_from_frontend.py`

2. Replace the sample data with your actual organization data

3. Run the import command/script

## Data Structure

The import expects organizations with the following fields:
- `id`: Unique identifier
- `name`: Organization name
- `org_type`: Type (HOKIMIYAT, AGENCY, ENTERPRISE)
- `region_id`: Region identifier
- `district_id`: District identifier
- `login`: Login username
- `password`: Password
- `center_lat`: Latitude coordinate
- `center_lng`: Longitude coordinate
- `enabled_modules`: Comma-separated list of enabled modules

## Troubleshooting

### Duplicate Login Error
If you encounter a "UNIQUE constraint failed: smartcity_api_organization.login" error:
1. Ensure each organization has a unique login
2. Or delete existing organizations before re-importing

### Authentication Issues
If you can't authenticate:
1. Verify the superadmin user exists: `python manage.py shell -c "from django.contrib.auth.models import User; print(User.objects.filter(username='superadmin').exists())"`
2. Reset the password: `python manage.py shell -c "from django.contrib.auth.models import User; u=User.objects.get(username='superadmin'); u.set_password('superadmin123'); u.save()"`

### Database Issues
If you need to start fresh:
1. Delete the database: `rm db.sqlite3`
2. Run migrations: `python manage.py migrate`
3. Re-run the import: `python manage.py import_frontend_orgs`