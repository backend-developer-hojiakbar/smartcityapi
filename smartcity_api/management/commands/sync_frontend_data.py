import json
import os
import random
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from ...models import (
    Region, District, Organization, UserProfile, Coordinate, DeviceHealth
)

class Command(BaseCommand):
    help = 'Synchronize frontend localStorage data with backend database'

    def handle(self, *args, **options):
        # Define Uzbekistan regions and districts (matching frontend structure)
        regions_data = [
            {
                'id': 'TASHKENT_CITY',
                'name': "Toshkent Shahri",
                'districts': [
                    {'id': 'CHILANZAR', 'name': "Chilonzor Tumani", 'center_lat': 41.2721, 'center_lng': 69.2045},
                    {'id': 'YUNUSABAD', 'name': "Yunusobod Tumani", 'center_lat': 41.3653, 'center_lng': 69.2934},
                    {'id': 'MIRZO_ULUGBEK', 'name': "Mirzo Ulug'bek", 'center_lat': 41.3283, 'center_lng': 69.3789},
                    {'id': 'YASHNOBOD', 'name': "Yashnobod Tumani", 'center_lat': 41.2933, 'center_lng': 69.3370},
                    {'id': 'SHAYXONTOHUR', 'name': "Shayxontohur", 'center_lat': 41.3214, 'center_lng': 69.2435},
                    {'id': 'SERGELI', 'name': "Sergeli Tumani", 'center_lat': 41.2185, 'center_lng': 69.2248},
                ]
            },
            {
                'id': 'FERGANA',
                'name': "Farg'ona Viloyati",
                'districts': [
                    {'id': 'FERGANA_CITY', 'name': "Farg'ona Shahar", 'center_lat': 40.3734, 'center_lng': 71.7978},
                    {'id': 'MARGILAN', 'name': "Marg'ilon Shahar", 'center_lat': 40.4772, 'center_lng': 71.7214},
                    {'id': 'KOKAND', 'name': "Qo'qon Shahar", 'center_lat': 40.5286, 'center_lng': 70.9426},
                    {'id': 'QUVA', 'name': "Quva Tumani", 'center_lat': 40.5218, 'center_lng': 72.0667},
                    {'id': 'Rishton', 'name': "Rishton Tumani", 'center_lat': 40.3547, 'center_lng': 71.2861},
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
                'id': 'ORG-FERGANA-CITY',
                'name': "Farg'ona Shahar (Chiqindi Monitoringi)",
                'org_type': 'HOKIMIYAT',
                'region_id': 'FERGANA',
                'district_id': 'FERGANA_CITY',
                'login': 'fergana_admin',
                'password': '123',
                'center_lat': 40.3734,
                'center_lng': 71.7978,
                'enabled_modules': 'DASHBOARD,WASTE'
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
            username = org_data['login']
            user, user_created = User.objects.get_or_create(
                username=username,
                defaults={
                    'email': f"{username}@smartcity.uz",
                    'is_staff': True,
                    'is_active': True
                }
            )
            if user_created:
                user.set_password(org_data['password'])
                user.save()
                self.stdout.write(f'  Created user: {user.username}')
            elif not user.check_password(org_data['password']):
                user.set_password(org_data['password'])
                user.save()
                self.stdout.write(f'  Updated password for user: {user.username}')
            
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
            superuser.set_password('19980912')
            superuser.save()
            self.stdout.write('Created superadmin user')
        elif not superuser.check_password('19980912'):
            superuser.set_password('19980912')
            superuser.save()
            self.stdout.write('Updated superadmin user password')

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

        self.stdout.write(
            self.style.SUCCESS('Successfully synchronized frontend data with backend database')
        )