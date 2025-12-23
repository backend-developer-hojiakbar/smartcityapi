import random
from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from ...models import (
    Region, District, Organization, UserProfile,
    Coordinate, DeviceHealth, MoistureSensor, AirSensor,
    SOSColumn, EcoViolation, WasteBin, Truck,
    Facility, Boiler, Room, Bus, CallRequest,
    ConstructionSite, UtilityNode, ReportEntry, Notification
)

class Command(BaseCommand):
    help = 'Populate database with sample data'

    def handle(self, *args, **options):
        # Create regions
        regions_data = [
            {'id': 'tashkent', 'name': 'Toshkent'},
            {'id': 'samarkand', 'name': 'Samarqand'},
            {'id': 'bukhara', 'name': 'Buxoro'},
            {'id': 'fergana', 'name': 'Farg\'ona'},
            {'id': 'andijan', 'name': 'Andijon'},
            {'id': 'namangan', 'name': 'Namangan'},
            {'id': 'khorezm', 'name': 'Xorazm'},
            {'id': 'karakalpakstan', 'name': 'Qoraqalpog\'iston'},
            {'id': 'navoiy', 'name': 'Navoiy'},
            {'id': 'qashqadaryo', 'name': 'Qashqadaryo'},
            {'id': 'surxondaryo', 'name': 'Surxondaryo'},
            {'id': 'jizzax', 'name': 'Jizzax'},
            {'id': 'sirdaryo', 'name': 'Sirdaryo'},
        ]
        
        regions = []
        for region_data in regions_data:
            region, created = Region.objects.get_or_create(
                id=region_data['id'],
                defaults={'name': region_data['name']}
            )
            regions.append(region)
            if created:
                self.stdout.write(f'Created region: {region.name}')
        
        # Create districts
        districts_data = [
            {'id': 'chilonzor', 'name': 'Chilonzor', 'region': regions[0]},
            {'id': 'mirzo_ulugbek', 'name': 'Mirzo Ulug\'bek', 'region': regions[0]},
            {'id': 'samarkand_center', 'name': 'Samarqand Markazi', 'region': regions[1]},
            {'id': 'fergana_center', 'name': 'Farg\'ona Markazi', 'region': regions[3]},
            {'id': 'margilon', 'name': 'Marg\'ilon', 'region': regions[3]},
            {'id': 'andijan_center', 'name': 'Andijon Markazi', 'region': regions[4]},
            {'id': 'namangan_center', 'name': 'Namangan Markazi', 'region': regions[5]},
            {'id': 'urganch', 'name': 'Urganch', 'region': regions[6]},
            {'id': 'nukus', 'name': 'Nukus', 'region': regions[7]},
            {'id': 'navoiy_center', 'name': 'Navoiy Markazi', 'region': regions[8]},
            {'id': 'qarshi', 'name': 'Qarshi', 'region': regions[9]},
            {'id': 'termiz', 'name': 'Termiz', 'region': regions[10]},
            {'id': 'jizzax_center', 'name': 'Jizzax Markazi', 'region': regions[11]},
            {'id': 'guliston', 'name': 'Guliston', 'region': regions[12]},
        ]
        
        districts = []
        for district_data in districts_data:
            district, created = District.objects.get_or_create(
                id=district_data['id'],
                defaults={
                    'name': district_data['name'],
                    'region': district_data['region'],
                    'center_lat': 41.311081,
                    'center_lng': 69.240524
                }
            )
            districts.append(district)
            if created:
                self.stdout.write(f'Created district: {district.name}')
        
        # Create organizations
        org_data = [
            {'id': 'tashkent_hokimiyati', 'name': 'Toshkent Shaxar Hokimiyati', 'org_type': 'HOKIMIYAT', 'region': regions[0], 'district': districts[0]},
            {'id': 'samarkand_hokimiyati', 'name': 'Samarqand Viloyat Hokimiyati', 'org_type': 'HOKIMIYAT', 'region': regions[1], 'district': districts[2]},
            {'id': 'fergana_hokimiyati', 'name': 'Farg\'ona Viloyat Hokimiyati', 'org_type': 'HOKIMIYAT', 'region': regions[3], 'district': districts[3]},
        ]
        
        organizations = []
        for org_datum in org_data:
            org, created = Organization.objects.get_or_create(
                id=org_datum['id'],
                defaults={
                    'name': org_datum['name'],
                    'org_type': org_datum['org_type'],
                    'region': org_datum['region'],
                    'district': org_datum['district'],
                    'login': org_datum['id'],
                    'center_lat': 41.311081,
                    'center_lng': 69.240524,
                    'enabled_modules': 'DASHBOARD,ANALYTICS,MOISTURE,CLIMATE,WASTE,AIR,CONSTRUCTION,ECO_CONTROL,LIGHT_INSPECTOR,SECURITY,TRANSPORT,CALL_CENTER'
                }
            )
            organizations.append(org)
            if created:
                self.stdout.write(f'Created organization: {org.name}')
        
        # Create users and profiles
        users_data = [
            {'username': 'superadmin', 'email': 'superadmin@example.com', 'password': 'superadmin123', 'role': 'SUPERADMIN'},
            {'username': 'admin', 'email': 'admin@example.com', 'password': 'admin123', 'role': 'ADMIN'},
            {'username': 'dispatcher', 'email': 'dispatcher@example.com', 'password': 'dispatcher123', 'role': 'DISPATCHER'},
        ]
        
        users = []
        for user_data in users_data:
            user, created = User.objects.get_or_create(
                username=user_data['username'],
                defaults={
                    'email': user_data['email'],
                    'is_staff': True,
                    'is_superuser': user_data['role'] == 'SUPERADMIN'
                }
            )
            if created:
                user.set_password(user_data['password'])
                user.save()
                self.stdout.write(f'Created user: {user.username}')
            
            profile, _ = UserProfile.objects.get_or_create(
                user=user,
                defaults={
                    'role': user_data['role'],
                    'organization': organizations[0] if user_data['role'] != 'SUPERADMIN' else None
                }
            )
            users.append(user)
        
        # Create coordinates
        coordinates = []
        for i in range(20):
            coord, created = Coordinate.objects.get_or_create(
                lat=41.311081 + random.uniform(-0.1, 0.1),
                lng=69.240524 + random.uniform(-0.1, 0.1)
            )
            coordinates.append(coord)
        
        # Create moisture sensors
        for i in range(5):
            # Create a unique device health record for each sensor
            device_health = DeviceHealth.objects.create(
                battery_level=random.randint(20, 100),
                signal_strength=random.randint(30, 100),
                firmware_version=f'v1.{random.randint(0, 5)}.{random.randint(0, 9)}',
                is_online=random.choice([True, False])
            )
            
            sensor, created = MoistureSensor.objects.get_or_create(
                id=f'moisture_{i+1}',
                defaults={
                    'location': random.choice(coordinates),
                    'level': random.randint(30, 90),
                    'status': random.choice(['OPTIMAL', 'WARNING', 'CRITICAL']),
                    'region': random.choice(regions).name,
                    'mfy': f'MFY-{random.randint(1, 100)}',
                    'device_health': device_health
                }
            )
            if created:
                self.stdout.write(f'Created moisture sensor: {sensor.id}')
        
        # Create air sensors
        for i in range(5):
            # Create a unique device health record for each sensor
            device_health = DeviceHealth.objects.create(
                battery_level=random.randint(20, 100),
                signal_strength=random.randint(30, 100),
                firmware_version=f'v1.{random.randint(0, 5)}.{random.randint(0, 9)}',
                is_online=random.choice([True, False])
            )
            
            sensor, created = AirSensor.objects.get_or_create(
                id=f'air_{i+1}',
                defaults={
                    'name': f'Havo Sifati Sensori {i+1}',
                    'location': random.choice(coordinates),
                    'mfy': f'MFY-{random.randint(1, 100)}',
                    'aqi': random.randint(20, 150),
                    'pm25': random.uniform(5.0, 50.0),
                    'pm10': random.uniform(10.0, 80.0),
                    'co2': random.uniform(300.0, 1000.0),
                    'no2': random.uniform(10.0, 100.0),
                    'o3': random.uniform(20.0, 120.0),
                    'status': random.choice(['OPTIMAL', 'WARNING', 'CRITICAL']),
                    'device_health': device_health
                }
            )
            if created:
                self.stdout.write(f'Created air sensor: {sensor.name}')
        
        # Create SOS columns
        for i in range(3):
            # Create a unique device health record for each column
            device_health = DeviceHealth.objects.create(
                battery_level=random.randint(20, 100),
                signal_strength=random.randint(30, 100),
                firmware_version=f'v1.{random.randint(0, 5)}.{random.randint(0, 9)}',
                is_online=random.choice([True, False])
            )
            
            sos, created = SOSColumn.objects.get_or_create(
                id=f'sos_{i+1}',
                defaults={
                    'name': f'SOS Ustun {i+1}',
                    'location': random.choice(coordinates),
                    'mfy': f'MFY-{random.randint(1, 100)}',
                    'status': random.choice(['IDLE', 'ACTIVE', 'MAINTENANCE']),
                    'camera_url': f'https://example.com/camera/sos_{i+1}.jpg',
                    'device_health': device_health
                }
            )
            if created:
                self.stdout.write(f'Created SOS column: {sos.name}')
        
        # Create waste bins
        for i in range(10):
            # Create a unique device health record for each bin
            device_health = DeviceHealth.objects.create(
                battery_level=random.randint(20, 100),
                signal_strength=random.randint(30, 100),
                firmware_version=f'v1.{random.randint(0, 5)}.{random.randint(0, 9)}',
                is_online=random.choice([True, False])
            )
            
            bin, created = WasteBin.objects.get_or_create(
                id=f'bin_{i+1}',
                defaults={
                    'location': random.choice(coordinates),
                    'address': f'{random.randint(1, 200)}-sonli uy, {random.choice(["Mustaqillik", "Amir Temur", "Navoiy", "Chilonzor"])[:10]} ko\'chasi',
                    'mfy': f'MFY-{random.randint(1, 100)}',
                    'fill_level': random.randint(0, 100),
                    'fill_rate': random.uniform(0.1, 5.0),
                    'image_url': f'https://example.com/bin/bin_{i+1}.jpg',
                    'is_full': random.choice([True, False]),
                    'device_health': device_health
                }
            )
            if created:
                self.stdout.write(f'Created waste bin: {bin.id}')
        
        # Create trucks
        for i in range(3):
            truck, created = Truck.objects.get_or_create(
                id=f'truck_{i+1}',
                defaults={
                    'driver_name': f'Haydovchi {random.choice(["Ali", "Vali", "Karim", "Tohir"])}',
                    'location': random.choice(coordinates),
                    'status': random.choice(['IDLE', 'BUSY', 'OFFLINE']),
                    'fuel_level': random.randint(20, 100),
                    'phone': f'+9989{random.randint(1000000, 9999999)}',
                    'plate_number': f'{random.randint(10, 99)}A{random.randint(100, 999)}AA'
                }
            )
            if created:
                self.stdout.write(f'Created truck: {truck.plate_number}')
        
        # Create facilities
        facility_types = ['SCHOOL', 'KINDERGARTEN', 'HOSPITAL']
        for i in range(3):
            facility, created = Facility.objects.get_or_create(
                id=f'facility_{i+1}',
                defaults={
                    'name': f'{random.choice(["Maktab", "Bog\'cha", "Kasalxona"])} #{random.randint(1, 50)}',
                    'facility_type': random.choice(facility_types),
                    'mfy': f'MFY-{random.randint(1, 100)}',
                    'overall_status': random.choice(['OPTIMAL', 'WARNING', 'CRITICAL']),
                    'energy_usage': random.uniform(100.0, 1000.0),
                    'efficiency_score': random.randint(60, 100),
                    'manager_name': f'Menejer {random.choice(["Jaloliddin", "Farhod", "Dilshod"])}'
                }
            )
            if created:
                self.stdout.write(f'Created facility: {facility.name}')
                
                # Create boilers for facility
                for j in range(2):
                    # Create a unique device health record for each boiler
                    device_health = DeviceHealth.objects.create(
                        battery_level=random.randint(20, 100),
                        signal_strength=random.randint(30, 100),
                        firmware_version=f'v1.{random.randint(0, 5)}.{random.randint(0, 9)}',
                        is_online=random.choice([True, False])
                    )
                    
                    boiler, _ = Boiler.objects.get_or_create(
                        id=f'boiler_{i+1}_{j+1}',
                        defaults={
                            'facility': facility,
                            'name': f'Qozon #{j+1}',
                            'temperature': random.uniform(70.0, 90.0),
                            'target_temp': 80.0,
                            'status': random.choice(['OPTIMAL', 'WARNING', 'CRITICAL']),
                            'device_health': device_health
                        }
                    )
                    
                    # Create rooms for boiler
                    for k in range(3):
                        Room.objects.get_or_create(
                            id=f'room_{i+1}_{j+1}_{k+1}',
                            defaults={
                                'boiler': boiler,
                                'name': f'Xona #{k+1}',
                                'temperature': random.uniform(20.0, 25.0),
                                'target_temp': 22.0,
                                'status': random.choice(['OPTIMAL', 'WARNING', 'CRITICAL'])
                            }
                        )
        
        # Create buses
        for i in range(5):
            bus, created = Bus.objects.get_or_create(
                id=f'bus_{i+1}',
                defaults={
                    'route_number': f'{random.randint(1, 100)}-{random.choice(["A", "B", "C"])}',
                    'plate_number': f'{random.randint(10, 99)}B{random.randint(100, 999)}BB',
                    'location': random.choice(coordinates),
                    'bearing': random.randint(0, 360),
                    'status': random.choice(['ON_TIME', 'DELAYED', 'AHEAD', 'STOPPED']),
                    'passengers': random.randint(0, 50),
                    'speed': random.uniform(0.0, 60.0),
                    'next_stop': f'{random.choice(["Chorsu", "Alisher Navoiy", "Olmazor", "Chilonzor"])} bekati',
                    'driver_name': f'Haydovchi {random.choice(["Rustam", "Bekzod", "Shoxruh"])}'
                }
            )
            if created:
                self.stdout.write(f'Created bus: {bus.route_number}')
        
        # Create call requests
        categories = ['INTERIOR', 'HEALTH', 'WASTE', 'GAS', 'WATER', 'ELECTRICITY', 'OTHER']
        for i in range(10):
            request, created = CallRequest.objects.get_or_create(
                id=f'request_{i+1}',
                defaults={
                    'citizen_name': f'Fuqaro {random.choice(["Ismoil", "Dilshoda", "Javlon", "Malika"])}',
                    'phone': f'+9989{random.randint(1000000, 9999999)}',
                    'transcript': f'Bu yerda muammo bor. {random.choice(["Chiqindi yig\'ilmagan", "Elektr nur chiqib turgan", "Suv yo\'q", "Issiq havo"])}',
                    'category': random.choice(categories),
                    'sentiment': random.choice(['ANGRY', 'NEUTRAL', 'CALM']),
                    'priority': random.choice(['HIGH', 'MEDIUM', 'LOW']),
                    'status': random.choice(['NEW', 'PROCESSING', 'ASSIGNED', 'RESOLVED', 'CLOSED']),
                    'ai_summary': f'Muammo: {random.choice(["Chiqindi yig\'ish", "Elektr ta\'minoti", "Suv yetishmovchiligi", "Havo sharoiti"])}',
                    'citizen_trust_score': random.randint(30, 100)
                }
            )
            if created:
                self.stdout.write(f'Created call request: {request.id}')
        
        # Create construction sites
        stages = ['KOTLOVAN', 'FUNDAMENT', 'KARKAS_1', 'KARKAS_FULL', 'TOM_YOPISH', 'PARDOZLASH']
        for i in range(3):
            site, created = ConstructionSite.objects.get_or_create(
                id=f'construction_{i+1}',
                defaults={
                    'name': f'Qurilish maydoni #{i+1}',
                    'address': f'{random.randint(1, 200)}-sonli uy, {random.choice(["Yangi Hayot", "Buyuk Ipak Yo\'li", "Shodlik", "Do\'stlik"])[:15]}',
                    'contractor_name': f'Quruvchi kompaniya {random.randint(1, 20)}',
                    'start_date': f'2025-{random.randint(1, 12):02d}-{random.randint(1, 28):02d}',
                    'current_ai_stage': random.choice(stages),
                    'ai_confidence': random.randint(70, 100),
                    'workers_count': random.randint(5, 50),
                    'cranes_count': random.randint(1, 5),
                    'trucks_count': random.randint(2, 10),
                    'overall_progress': random.randint(10, 90),
                    'status': random.choice(['ON_TRACK', 'WARNING', 'CRITICAL'])
                }
            )
            if created:
                self.stdout.write(f'Created construction site: {site.name}')
        
        # Create utility nodes
        utility_types = ['ELECTRICITY', 'WATER', 'GAS']
        for i in range(6):
            # Create a unique coordinate for each utility node
            coord = Coordinate.objects.create(
                lat=41.311081 + random.uniform(-0.1, 0.1),
                lng=69.240524 + random.uniform(-0.1, 0.1)
            )
            
            node, created = UtilityNode.objects.get_or_create(
                id=f'util_{i+1}',
                defaults={
                    'name': f'{random.choice(["Elektr", "Suv", "Gaz"])} tarmog\'i #{i+1}',
                    'mfy': f'MFY-{random.randint(1, 100)}',
                    'utility_type': random.choice(utility_types),
                    'status': random.choice(['ACTIVE', 'OUTAGE', 'WARNING', 'MAINTENANCE']),
                    'location': coord,
                    'active_tickets': random.randint(0, 10),
                    'load': random.uniform(0.0, 100.0),
                    'capacity': f'{random.randint(100, 1000)} MW' if utility_types[i % 3] == 'ELECTRICITY' else f'{random.randint(100, 1000)} m³/h',
                    'address': f'{random.randint(1, 200)}-sonli uy, {random.choice(["Olmazor", "Chilonzor", "Mirzo Ulug\'bek", "Shayxontohur"])[:12]}'
                }
            )
            if created:
                self.stdout.write(f'Created utility node: {node.name}')
        
        # Create report entries
        report_categories = ['CLIMATE', 'WASTE', 'MOISTURE', 'AIR', 'SECURITY', 'LIGHT', 'CONSTRUCTION', 'TRANSPORT', 'ECO_CONTROL', 'OTHER']
        for i in range(15):
            report, created = ReportEntry.objects.get_or_create(
                id=f'report_{i+1}',
                defaults={
                    'category': random.choice(report_categories),
                    'region': random.choice(regions).name,
                    'mfy': f'MFY-{random.randint(1, 100)}',
                    'location_name': f'{random.choice(["Maktab", "Park", "MFY", "Kasalxona"])} #{random.randint(1, 50)}',
                    'metric_label': random.choice(['Harorat', 'Namlik', 'AQI', 'Chiqindi darajasi']),
                    'value': f'{random.randint(15, 35)}°C' if 'Harorat' in random.choice(['Harorat', 'Namlik', 'AQI', 'Chiqindi darajasi']) else f'{random.randint(30, 90)}%',
                    'status': random.choice(['OPTIMAL', 'WARNING', 'CRITICAL']),
                    'responsible': f'{random.choice(["Hokimiyat", "Boshqarma", "Korxona"])} {random.randint(1, 10)}'
                }
            )
            if created:
                self.stdout.write(f'Created report entry: {report.id}')
        
        # Create notifications
        notification_types = ['INFO', 'WARNING', 'CRITICAL']
        for i in range(20):
            notification, created = Notification.objects.get_or_create(
                id=f'notif_{i+1}',
                defaults={
                    'title': random.choice(['Yangiliklar', 'Ogohlantirish', 'Shikoyat', 'Hisobot']),
                    'message': f'Bu muhim xabar. {random.choice(["Tizim yangilandi", "Muammo aniqlandi", "Masala hal etildi", "Reja o\'zgartirildi"])}',
                    'notification_type': random.choice(notification_types),
                    'read': random.choice([True, False]),
                    'user': random.choice(users)
                }
            )
            if created:
                self.stdout.write(f'Created notification: {notification.id}')
        
        self.stdout.write(
            self.style.SUCCESS('Successfully populated database with sample data')
        )