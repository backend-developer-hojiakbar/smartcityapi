import json
import os
import random
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from ...models import (
    Region, District, Organization, UserProfile, Coordinate, DeviceHealth
)

class Command(BaseCommand):
    help = 'Import organizations from frontend localStorage data'

    def handle(self, *args, **options):
        # Define Uzbekistan regions and districts
        regions_data = [
            {
                'id': 'tashkent_city',
                'name': 'Toshkent Shahri',
                'center_lat': 41.2995,
                'center_lng': 69.2401,
                'districts': [
                    {'id': 'chilonzor', 'name': 'Chilonzor', 'center_lat': 41.2995, 'center_lng': 69.2401},
                    {'id': 'mirobod', 'name': 'Mirobod', 'center_lat': 41.3110, 'center_lng': 69.2405},
                    {'id': 'mirzo_ulugbek', 'name': 'Mirzo Ulug\'bek', 'center_lat': 41.3225, 'center_lng': 69.2509},
                    {'id': 'yashnobod', 'name': 'Yashnobod', 'center_lat': 41.3340, 'center_lng': 69.2613},
                    {'id': 'yunusobod', 'name': 'Yunusobod', 'center_lat': 41.3455, 'center_lng': 69.2717},
                ]
            },
            {
                'id': 'samarkand',
                'name': 'Samarqand',
                'center_lat': 39.6542,
                'center_lng': 66.9597,
                'districts': [
                    {'id': 'samarkand_central', 'name': 'Samarqand Markazi', 'center_lat': 39.6542, 'center_lng': 66.9597},
                    {'id': 'urgut', 'name': 'Urgut', 'center_lat': 39.6657, 'center_lng': 66.9701},
                    {'id': 'kishlak', 'name': 'Kishlak', 'center_lat': 39.6772, 'center_lng': 66.9805},
                ]
            },
            {
                'id': 'bukhara',
                'name': 'Buxoro',
                'center_lat': 39.7676,
                'center_lng': 64.4415,
                'districts': [
                    {'id': 'bukhara_central', 'name': 'Buxoro Markazi', 'center_lat': 39.7676, 'center_lng': 64.4415},
                    {'id': 'romitan', 'name': 'Romitan', 'center_lat': 39.7791, 'center_lng': 64.4519},
                ]
            }
        ]

        # Create regions and districts
        for region_data in regions_data:
            region, created = Region.objects.get_or_create(
                id=region_data['id'],
                defaults={
                    'name': region_data['name']
                }
            )
            if created:
                self.stdout.write(f'Created region: {region.name}')
            
            for district_data in region_data['districts']:
                district, created = District.objects.get_or_create(
                    id=district_data['id'],
                    defaults={
                        'name': district_data['name'],
                        'region': region,
                        'center_lat': district_data['center_lat'],
                        'center_lng': district_data['center_lng']
                    }
                )
                if created:
                    self.stdout.write(f'  Created district: {district.name}')

        # Create organizations (matching frontend data structure)
        orgs_data = [
            {
                'id': 'ORG-1',
                'name': 'Toshkent Shaxar Hokimiyati',
                'org_type': 'HOKIMIYAT',
                'region_id': 'tashkent_city',
                'district_id': 'chilonzor',
                'login': 'tashkent_admin',
                'password': '12345',
                'center_lat': 41.2995,
                'center_lng': 69.2401,
                'enabled_modules': 'DASHBOARD,ANALYTICS,MOISTURE,CLIMATE,WASTE,AIR,CONSTRUCTION,ECO_CONTROL,LIGHT_INSPECTOR,SECURITY,TRANSPORT,CALL_CENTER'
            },
            {
                'id': 'ORG-2',
                'name': 'Samarqand Viloyat Hokimiyati',
                'org_type': 'HOKIMIYAT',
                'region_id': 'samarkand',
                'district_id': 'samarkand_central',
                'login': 'samarkand_admin',
                'password': '12345',
                'center_lat': 39.6542,
                'center_lng': 66.9597,
                'enabled_modules': 'DASHBOARD,ANALYTICS,MOISTURE,CLIMATE,WASTE,AIR,CONSTRUCTION,ECO_CONTROL,LIGHT_INSPECTOR,SECURITY,TRANSPORT,CALL_CENTER'
            },
            {
                'id': 'ORG-3',
                'name': 'Buxoro Viloyat Hokimiyati',
                'org_type': 'HOKIMIYAT',
                'region_id': 'bukhara',
                'district_id': 'bukhara_central',
                'login': 'bukhara_admin',
                'password': '12345',
                'center_lat': 39.7676,
                'center_lng': 64.4415,
                'enabled_modules': 'DASHBOARD,ANALYTICS,MOISTURE,CLIMATE,WASTE,AIR,CONSTRUCTION,ECO_CONTROL,LIGHT_INSPECTOR,SECURITY,TRANSPORT,CALL_CENTER'
            }
        ]

        # Create organizations
        for org_data in orgs_data:
            # Get region and district
            try:
                region = Region.objects.get(id=org_data['region_id'])
                district = District.objects.get(id=org_data['district_id'])
            except (Region.DoesNotExist, District.DoesNotExist):
                self.stdout.write(f"Skipping {org_data['name']} - region or district not found")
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
                self.stdout.write(f'Created organization: {org.name}')
            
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
                self.stdout.write(f'  Created user: {user.username}')
            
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
                self.stdout.write(f'  Created user profile for: {user.username}')

        # Create superadmin user if not exists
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
            self.stdout.write('Created superadmin user')

        # Create superadmin profile
        super_profile, profile_created = UserProfile.objects.get_or_create(
            user=superuser,
            defaults={
                'role': 'SUPERADMIN',
                'phone': '+998991234567'
            }
        )
        if profile_created:
            self.stdout.write('Created superadmin profile')

        # Also ensure the admin user has the correct password
        admin_user, admin_created = User.objects.get_or_create(
            username='admin',
            defaults={
                'email': 'admin@smartcity.uz',
                'is_staff': True,
                'is_superuser': True,
                'is_active': True
            }
        )
        if admin_created or not admin_user.check_password('admin123'):
            admin_user.set_password('admin123')
            admin_user.save()
            self.stdout.write('Updated admin user password')

        self.stdout.write(
            self.style.SUCCESS('Successfully imported frontend organizations to backend database')
        )