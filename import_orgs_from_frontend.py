#!/usr/bin/env python
"""
Script to import organizations from frontend localStorage to Django backend
"""

import os
import sys
import django
import json

# Add the backend directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '.'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'smartcity_backend.settings')

# Setup Django
django.setup()

from django.contrib.auth.models import User
from smartcity_api.models import Region, District, Organization, UserProfile
import random

def import_organizations():
    """Import organizations from frontend data to backend database"""
    
    print("Starting organization import...")
    
    # Define regions and districts (matching your frontend structure)
    regions_data = [
        {
            'id': 'tashkent',
            'name': 'Toshkent',
            'districts': [
                {'id': 'chilonzor', 'name': 'Chilonzor'},
                {'id': 'mirobod', 'name': 'Mirobod'},
                {'id': 'mirzo_ulugbek', 'name': 'Mirzo Ulug\'bek'},
                {'id': 'yashnobod', 'name': 'Yashnobod'},
                {'id': 'yunusobod', 'name': 'Yunusobod'},
            ]
        },
        {
            'id': 'samarkand',
            'name': 'Samarqand',
            'districts': [
                {'id': 'samarkand_center', 'name': 'Samarqand Markazi'},
                {'id': 'urgut', 'name': 'Urgut'},
                {'id': 'kishlak', 'name': 'Kishlak'},
            ]
        },
        {
            'id': 'bukhara',
            'name': 'Buxoro',
            'districts': [
                {'id': 'bukhara_center', 'name': 'Buxoro Markazi'},
                {'id': 'romitan', 'name': 'Romitan'},
            ]
        }
    ]
    
    # Create regions and districts
    for region_data in regions_data:
        region, created = Region.objects.get_or_create(
            id=region_data['id'],
            defaults={'name': region_data['name']}
        )
        if created:
            print(f"Created region: {region.name}")
        
        for district_data in region_data['districts']:
            district, created = District.objects.get_or_create(
                id=district_data['id'],
                defaults={
                    'name': district_data['name'],
                    'region': region,
                    'center_lat': 41.311081,
                    'center_lng': 69.240524
                }
            )
            if created:
                print(f"  Created district: {district.name}")
    
    # Sample organizations data (you can replace this with actual data from your frontend)
    orgs_data = [
        {
            'id': 'ORG-001',
            'name': 'Toshkent Shaxar Hokimiyati',
            'org_type': 'HOKIMIYAT',
            'region_id': 'tashkent',
            'district_id': 'chilonzor',
            'login': 'tashkent_hokimiyat',
            'password': '12345',
            'center_lat': 41.311081,
            'center_lng': 69.240524,
            'enabled_modules': 'DASHBOARD,ANALYTICS,MOISTURE,CLIMATE,WASTE,AIR,CONSTRUCTION,ECO_CONTROL,LIGHT_INSPECTOR,SECURITY,TRANSPORT,CALL_CENTER'
        },
        {
            'id': 'ORG-002',
            'name': 'Samarqand Viloyat Hokimiyati',
            'org_type': 'HOKIMIYAT',
            'region_id': 'samarkand',
            'district_id': 'samarkand_center',
            'login': 'samarkand_hokimiyat',
            'password': '12345',
            'center_lat': 39.6542,
            'center_lng': 66.9597,
            'enabled_modules': 'DASHBOARD,ANALYTICS,MOISTURE,CLIMATE,WASTE,AIR,CONSTRUCTION,ECO_CONTROL,LIGHT_INSPECTOR,SECURITY,TRANSPORT,CALL_CENTER'
        },
        {
            'id': 'ORG-003',
            'name': 'Buxoro Viloyat Hokimiyati',
            'org_type': 'HOKIMIYAT',
            'region_id': 'bukhara',
            'district_id': 'bukhara_center',
            'login': 'bukhara_hokimiyat',
            'password': '12345',
            'center_lat': 39.7676,
            'center_lng': 64.4415,
            'enabled_modules': 'DASHBOARD,ANALYTICS,MOISTURE,CLIMATE,WASTE,AIR,CONSTRUCTION,ECO_CONTROL,LIGHT_INSPECTOR,SECURITY,TRANSPORT,CALL_CENTER'
        }
    ]
    
    # Create organizations
    for org_data in orgs_data:
        try:
            region = Region.objects.get(id=org_data['region_id'])
            district = District.objects.get(id=org_data['district_id'])
        except (Region.DoesNotExist, District.DoesNotExist):
            print(f"Skipping {org_data['name']} - region or district not found")
            continue
        
        # Create organization
        org, created = Organization.objects.get_or_create(
            id=org_data['id'],
            defaults={
                'name': org_data['name'],
                'org_type': org_data['org_type'],
                'region': region,
                'district': district,
                'login': org_data['login'],
                'password': org_data['password'],
                'center_lat': org_data['center_lat'],
                'center_lng': org_data['center_lng'],
                'enabled_modules': org_data['enabled_modules']
            }
        )
        if created:
            print(f"Created organization: {org.name}")
        else:
            # Update existing organization
            org.name = org_data['name']
            org.org_type = org_data['org_type']
            org.region = region
            org.district = district
            org.login = org_data['login']
            org.password = org_data['password']
            org.center_lat = org_data['center_lat']
            org.center_lng = org_data['center_lng']
            org.enabled_modules = org_data['enabled_modules']
            org.save()
            print(f"Updated organization: {org.name}")
        
        # Create admin user for the organization
        username = f"{org_data['login']}_admin"
        user, user_created = User.objects.get_or_create(
            username=username,
            defaults={
                'email': f"{username}@smartcity.uz",
                'is_staff': True,
                'is_active': True
            }
        )
        if user_created:
            user.set_password('12345')
            user.save()
            print(f"  Created user: {user.username}")
        else:
            # Update password if needed
            if not user.check_password('12345'):
                user.set_password('12345')
                user.save()
                print(f"  Updated password for user: {user.username}")
        
        # Create user profile
        profile, profile_created = UserProfile.objects.get_or_create(
            user=user,
            defaults={
                'organization': org,
                'role': 'ADMIN',
                'phone': f"+9989{random.randint(1000000, 9999999)}"
            }
        )
        if profile_created:
            print(f"  Created user profile for: {user.username}")
    
    # Ensure superadmin user exists
    superuser, created = User.objects.get_or_create(
        username='superadmin',
        defaults={
            'email': 'superadmin@smartcity.uz',
            'is_staff': True,
            'is_superuser': True,
            'is_active': True
        }
    )
    if created:
        superuser.set_password('superadmin123')
        superuser.save()
        print("Created superadmin user")
    else:
        # Update password if needed
        if not superuser.check_password('superadmin123'):
            superuser.set_password('superadmin123')
            superuser.save()
            print("Updated superadmin user password")
    
    # Create superadmin profile
    super_profile, profile_created = UserProfile.objects.get_or_create(
        user=superuser,
        defaults={
            'role': 'SUPERADMIN',
            'phone': '+998991234567'
        }
    )
    if profile_created:
        print("Created superadmin profile")
    
    print("\nImport completed successfully!")
    print("You can now access the API with superadmin/superadmin123 credentials")

if __name__ == "__main__":
    import_organizations()