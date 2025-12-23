from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator
from django.utils import timezone

# Core Models

class Region(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=100)
    image = models.URLField(blank=True, null=True)
    
    def __str__(self):
        return str(self.name)
    
    class Meta:
        verbose_name = "Region"
        verbose_name_plural = "Regions"


class District(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=100)
    region = models.ForeignKey(Region, on_delete=models.CASCADE, related_name='districts')
    center_lat = models.FloatField(default=0.0)
    center_lng = models.FloatField(default=0.0)
    
    def __str__(self):
        return str(f"{self.name} ({self.region.name})")
    
    class Meta:
        verbose_name = "District"
        verbose_name_plural = "Districts"


class Organization(models.Model):
    ORG_TYPES = [
        ('HOKIMIYAT', 'Hokimiyat'),
        ('AGENCY', 'Agency'),
        ('ENTERPRISE', 'Enterprise'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=200)
    org_type = models.CharField(max_length=20, choices=ORG_TYPES)
    region = models.ForeignKey(Region, on_delete=models.CASCADE)
    district = models.ForeignKey(District, on_delete=models.CASCADE)
    login = models.CharField(max_length=100, unique=True)
    password = models.CharField(max_length=128)  # Hashed password
    center_lat = models.FloatField(default=0.0)
    center_lng = models.FloatField(default=0.0)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Enabled modules as a comma-separated string
    enabled_modules = models.TextField(default='DASHBOARD')
    
    def __str__(self):
        return str(self.name)
    
    class Meta:
        verbose_name = "Organization"
        verbose_name_plural = "Organizations"


class UserProfile(models.Model):
    USER_ROLES = [
        ('SUPERADMIN', 'Super Admin'),
        ('ADMIN', 'Admin'),
        ('DISPATCHER', 'Dispatcher'),
        ('TECHNICIAN', 'Technician'),
        ('DRIVER', 'Driver'),
    ]
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    organization = models.ForeignKey(Organization, on_delete=models.CASCADE, null=True, blank=True)
    role = models.CharField(max_length=20, choices=USER_ROLES, default='ADMIN')
    phone = models.CharField(max_length=20, blank=True)
    created_at = models.DateTimeField(default=timezone.now)
    
    def __str__(self):
        return f"{self.user.username} - {self.role}"
    
    class Meta:
        verbose_name = "User Profile"
        verbose_name_plural = "User Profiles"

# Device and Sensor Models

class DeviceHealth(models.Model):
    battery_level = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], default=100)
    signal_strength = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], default=50)
    last_ping = models.DateTimeField(default=timezone.now)
    firmware_version = models.CharField(max_length=50, default='v1.0.0')
    is_online = models.BooleanField(default=True)
    
    def __str__(self):
        return f"Battery: {self.battery_level}%, Signal: {self.signal_strength}%"
    
    class Meta:
        verbose_name = "Device Health"
        verbose_name_plural = "Device Health Records"


class Coordinate(models.Model):
    lat = models.FloatField()
    lng = models.FloatField()
    
    def __str__(self):
        return f"({self.lat}, {self.lng})"
    
    class Meta:
        verbose_name = "Coordinate"
        verbose_name_plural = "Coordinates"


class MoistureSensor(models.Model):
    SENSOR_STATUS = [
        ('OPTIMAL', 'Optimal'),
        ('WARNING', 'Warning'),
        ('CRITICAL', 'Critical'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    location = models.ForeignKey(Coordinate, on_delete=models.CASCADE)
    level = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], default=50)
    status = models.CharField(max_length=10, choices=SENSOR_STATUS, default='OPTIMAL')
    region = models.CharField(max_length=100)
    mfy = models.CharField(max_length=100)  # Mahalla Fuqarolar Yig'ini
    device_health = models.OneToOneField(DeviceHealth, on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Moisture Sensor {self.id} - {self.level}%"
    
    class Meta:
        verbose_name = "Moisture Sensor"
        verbose_name_plural = "Moisture Sensors"


class AirSensor(models.Model):
    SENSOR_STATUS = [
        ('OPTIMAL', 'Optimal'),
        ('WARNING', 'Warning'),
        ('CRITICAL', 'Critical'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=100)
    location = models.ForeignKey(Coordinate, on_delete=models.CASCADE)
    mfy = models.CharField(max_length=100)
    aqi = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(500)], default=50)  # Air Quality Index
    pm25 = models.FloatField(default=0.0)  # Particulate Matter 2.5
    pm10 = models.FloatField(default=0.0)  # Particulate Matter 10
    co2 = models.FloatField(default=400.0)  # Carbon Dioxide
    no2 = models.FloatField(default=0.0)  # Nitrogen Dioxide
    o3 = models.FloatField(default=0.0)  # Ozone
    status = models.CharField(max_length=10, choices=SENSOR_STATUS, default='OPTIMAL')
    last_update = models.DateTimeField(default=timezone.now)
    device_health = models.OneToOneField(DeviceHealth, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"Air Sensor {self.name} - AQI: {self.aqi}"
    
    class Meta:
        verbose_name = "Air Quality Sensor"
        verbose_name_plural = "Air Quality Sensors"


class SOSColumn(models.Model):
    SOS_STATUS = [
        ('IDLE', 'Idle'),
        ('ACTIVE', 'Active'),
        ('MAINTENANCE', 'Maintenance'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=100)
    location = models.ForeignKey(Coordinate, on_delete=models.CASCADE)
    mfy = models.CharField(max_length=100)
    status = models.CharField(max_length=15, choices=SOS_STATUS, default='IDLE')
    camera_url = models.URLField(blank=True)
    last_test = models.DateTimeField(default=timezone.now)
    device_health = models.OneToOneField(DeviceHealth, on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"SOS Column {self.name} - {self.status}"
    
    class Meta:
        verbose_name = "SOS Column"
        verbose_name_plural = "SOS Columns"


class EcoViolation(models.Model):
    VIOLATION_TYPES = [
        ('TRASH_DUMPING', 'Trash Dumping'),
        ('LITTERING', 'Littering'),
        ('BURNING', 'Burning'),
    ]
    
    VIOLATION_STATUS = [
        ('NEW', 'New'),
        ('PROCESSING', 'Processing'),
        ('RESOLVED', 'Resolved'),
        ('REJECTED', 'Rejected'),
    ]
    
    GENDER_CHOICES = [
        ('MALE', 'Male'),
        ('FEMALE', 'Female'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    timestamp = models.DateTimeField(default=timezone.now)
    location_name = models.CharField(max_length=200)
    mfy = models.CharField(max_length=100)
    image_url = models.URLField()
    detected_object = models.CharField(max_length=20, choices=VIOLATION_TYPES)
    confidence = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], default=80)
    status = models.CharField(max_length=15, choices=VIOLATION_STATUS, default='NEW')
    face_id = models.CharField(max_length=100, blank=True)
    match_score = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], default=0)
    estimated_age = models.IntegerField(validators=[MinValueValidator(0)], default=25)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, blank=True)
    offender_name = models.CharField(max_length=100, blank=True)
    face_image_url = models.URLField(blank=True)
    
    def __str__(self):
        return f"Eco Violation {self.id} - {self.detected_object}"
    
    class Meta:
        verbose_name = "Eco Violation"
        verbose_name_plural = "Eco Violations"

# Waste Management Models

class WasteBin(models.Model):
    id = models.CharField(max_length=50, primary_key=True)
    location = models.ForeignKey(Coordinate, on_delete=models.CASCADE)
    address = models.CharField(max_length=300)
    mfy = models.CharField(max_length=100)
    fill_level = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], default=0)
    fill_rate = models.FloatField(default=0.0)  # % per hour velocity
    last_analysis = models.DateTimeField(default=timezone.now)
    image_url = models.URLField()
    camera_url = models.URLField(blank=True)
    
    STREAM_TYPES = [
        ('STATIC', 'Static'),
        ('MJPEG', 'MJPEG'),
        ('HLS', 'HLS'),
    ]
    stream_type = models.CharField(max_length=10, choices=STREAM_TYPES, default='STATIC')
    is_full = models.BooleanField(default=False)
    assigned_driver_id = models.CharField(max_length=50, blank=True, null=True)
    device_health = models.OneToOneField(DeviceHealth, on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Waste Bin {self.id} - {self.fill_level}% full"
    
    class Meta:
        verbose_name = "Waste Bin"
        verbose_name_plural = "Waste Bins"


class Truck(models.Model):
    TRUCK_STATUS = [
        ('IDLE', 'Idle'),
        ('BUSY', 'Busy'),
        ('OFFLINE', 'Offline'),
    ]
    
    GPS_PROTOCOLS = [
        ('HTTP', 'HTTP'),
        ('MQTT', 'MQTT'),
        ('TCP', 'TCP'),
    ]
    
    GPS_STATUS = [
        ('ONLINE', 'Online'),
        ('OFFLINE', 'Offline'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    driver_name = models.CharField(max_length=100)
    location = models.ForeignKey(Coordinate, on_delete=models.CASCADE)
    status = models.CharField(max_length=10, choices=TRUCK_STATUS, default='IDLE')
    fuel_level = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], default=100)
    phone = models.CharField(max_length=20)
    plate_number = models.CharField(max_length=20, blank=True)
    gps_device_id = models.CharField(max_length=50, blank=True)
    gps_protocol = models.CharField(max_length=10, choices=GPS_PROTOCOLS, blank=True)
    gps_status = models.CharField(max_length=10, choices=GPS_STATUS, blank=True)
    gps_last_signal = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Truck {self.plate_number} - {self.driver_name}"
    
    class Meta:
        verbose_name = "Truck"
        verbose_name_plural = "Trucks"


class TruckTask(models.Model):
    TASK_PRIORITY = [
        ('NORMAL', 'Normal'),
        ('URGENT', 'Urgent'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    bin = models.ForeignKey(WasteBin, on_delete=models.CASCADE)
    truck = models.ForeignKey(Truck, on_delete=models.CASCADE)
    address = models.CharField(max_length=300)
    location = models.ForeignKey(Coordinate, on_delete=models.CASCADE, related_name='task_locations')
    image_url = models.URLField()
    timestamp = models.DateTimeField(default=timezone.now)
    priority = models.CharField(max_length=10, choices=TASK_PRIORITY, default='NORMAL')
    completed = models.BooleanField(default=False)
    completed_at = models.DateTimeField(blank=True, null=True)
    
    def __str__(self):
        return f"Task {self.id} for Bin {self.bin.id}"
    
    class Meta:
        verbose_name = "Truck Task"
        verbose_name_plural = "Truck Tasks"

# Facility Management Models

class Facility(models.Model):
    FACILITY_TYPES = [
        ('SCHOOL', 'School'),
        ('KINDERGARTEN', 'Kindergarten'),
        ('HOSPITAL', 'Hospital'),
    ]
    
    SENSOR_STATUS = [
        ('OPTIMAL', 'Optimal'),
        ('WARNING', 'Warning'),
        ('CRITICAL', 'Critical'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=200)
    facility_type = models.CharField(max_length=20, choices=FACILITY_TYPES)
    mfy = models.CharField(max_length=100)
    overall_status = models.CharField(max_length=10, choices=SENSOR_STATUS, default='OPTIMAL')
    energy_usage = models.FloatField(default=0.0)  # kWh daily
    efficiency_score = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], default=70)
    manager_name = models.CharField(max_length=100, blank=True)
    last_maintenance = models.DateTimeField(blank=True, null=True)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.facility_type})"
    
    class Meta:
        verbose_name = "Facility"
        verbose_name_plural = "Facilities"


class Boiler(models.Model):
    SENSOR_STATUS = [
        ('OPTIMAL', 'Optimal'),
        ('WARNING', 'Warning'),
        ('CRITICAL', 'Critical'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    facility = models.ForeignKey(Facility, on_delete=models.CASCADE, related_name='boilers')
    name = models.CharField(max_length=100)
    temperature = models.FloatField(default=75.0)
    target_temp = models.FloatField(default=75.0)
    status = models.CharField(max_length=10, choices=SENSOR_STATUS, default='OPTIMAL')
    device_health = models.OneToOneField(DeviceHealth, on_delete=models.CASCADE)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Boiler {self.name} - {self.temperature}°C"
    
    class Meta:
        verbose_name = "Boiler"
        verbose_name_plural = "Boilers"


class Room(models.Model):
    SENSOR_STATUS = [
        ('OPTIMAL', 'Optimal'),
        ('WARNING', 'Warning'),
        ('CRITICAL', 'Critical'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    boiler = models.ForeignKey(Boiler, on_delete=models.CASCADE, related_name='rooms')
    name = models.CharField(max_length=100)
    temperature = models.FloatField(default=22.0)
    target_temp = models.FloatField(default=22.0)
    status = models.CharField(max_length=10, choices=SENSOR_STATUS, default='OPTIMAL')
    
    def __str__(self):
        return f"Room {self.name} - {self.temperature}°C"
    
    class Meta:
        verbose_name = "Room"
        verbose_name_plural = "Rooms"

# Transport Models

class Bus(models.Model):
    BUS_STATUS = [
        ('ON_TIME', 'On Time'),
        ('DELAYED', 'Delayed'),
        ('AHEAD', 'Ahead'),
        ('STOPPED', 'Stopped'),
        ('SOS', 'SOS'),
    ]
    
    FATIGUE_LEVELS = [
        ('LOW', 'Low'),
        ('MEDIUM', 'Medium'),
        ('HIGH', 'High'),
    ]
    
    DOOR_STATUS = [
        ('OPEN', 'Open'),
        ('CLOSED', 'Closed'),
    ]
    
    AC_STATUS = [
        ('ON', 'On'),
        ('OFF', 'Off'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    route_number = models.CharField(max_length=20)
    plate_number = models.CharField(max_length=20)
    location = models.ForeignKey(Coordinate, on_delete=models.CASCADE)
    bearing = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(360)], default=0)
    status = models.CharField(max_length=10, choices=BUS_STATUS, default='ON_TIME')
    passengers = models.IntegerField(validators=[MinValueValidator(0)], default=0)
    speed = models.FloatField(default=0.0)  # km/h
    next_stop = models.CharField(max_length=100)
    driver_name = models.CharField(max_length=100)
    
    # Advanced Telemetry
    fuel_level = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], default=100)
    engine_temp = models.FloatField(default=80.0)  # Celsius
    rpm = models.IntegerField(default=0)  # Motor RPM
    door_status = models.CharField(max_length=10, choices=DOOR_STATUS, default='CLOSED')
    ac_status = models.CharField(max_length=10, choices=AC_STATUS, default='ON')
    cabin_temp = models.FloatField(default=22.0)  # Celsius
    
    # Driver Health (IoT Watch)
    driver_heart_rate = models.IntegerField(validators=[MinValueValidator(0)], default=70)
    driver_fatigue_level = models.CharField(max_length=10, choices=FATIGUE_LEVELS, default='LOW')
    
    # CCTV Feeds
    front_camera_url = models.URLField(blank=True)
    driver_camera_url = models.URLField(blank=True)
    cabin_camera_url = models.URLField(blank=True)
    
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Bus {self.route_number} - {self.plate_number}"
    
    class Meta:
        verbose_name = "Bus"
        verbose_name_plural = "Buses"

# Call Center Models

class CallRequest(models.Model):
    REQUEST_CATEGORIES = [
        ('INTERIOR', 'Interior'),
        ('HEALTH', 'Health'),
        ('WASTE', 'Waste'),
        ('GAS', 'Gas'),
        ('WATER', 'Water'),
        ('ELECTRICITY', 'Electricity'),
        ('OTHER', 'Other'),
    ]
    
    TICKET_STATUS = [
        ('NEW', 'New'),
        ('PROCESSING', 'Processing'),
        ('ASSIGNED', 'Assigned'),
        ('RESOLVED', 'Resolved'),
        ('CLOSED', 'Closed'),
    ]
    
    SENTIMENT_CHOICES = [
        ('ANGRY', 'Angry'),
        ('NEUTRAL', 'Neutral'),
        ('CALM', 'Calm'),
    ]
    
    PRIORITY_CHOICES = [
        ('HIGH', 'High'),
        ('MEDIUM', 'Medium'),
        ('LOW', 'Low'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    citizen_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)
    transcript = models.TextField()
    audio_url = models.URLField(blank=True)
    timestamp = models.DateTimeField(default=timezone.now)
    category = models.CharField(max_length=20, choices=REQUEST_CATEGORIES)
    sentiment = models.CharField(max_length=10, choices=SENTIMENT_CHOICES, default='NEUTRAL')
    priority = models.CharField(max_length=10, choices=PRIORITY_CHOICES, default='MEDIUM')
    status = models.CharField(max_length=15, choices=TICKET_STATUS, default='NEW')
    
    # Advanced Routing Data
    assigned_org = models.CharField(max_length=100, blank=True)
    deadline = models.DateTimeField(blank=True, null=True)
    address = models.CharField(max_length=300, blank=True)
    location = models.ForeignKey(Coordinate, on_delete=models.CASCADE, blank=True, null=True, related_name='request_locations')
    
    # AI & History
    ai_summary = models.TextField()
    keywords = models.TextField(blank=True)  # Comma-separated keywords
    citizen_trust_score = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], default=50)
    
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Request {self.id} - {self.category}"
    
    class Meta:
        verbose_name = "Call Request"
        verbose_name_plural = "Call Requests"


class CallRequestTimeline(models.Model):
    TIMELINE_STATUS = [
        ('DONE', 'Done'),
        ('PENDING', 'Pending'),
    ]
    
    request = models.ForeignKey(CallRequest, on_delete=models.CASCADE, related_name='timeline')
    step = models.CharField(max_length=100)
    timestamp = models.DateTimeField(default=timezone.now)
    actor = models.CharField(max_length=100)  # "Operator", "AI", "Ivanov I. (HududGaz)"
    status = models.CharField(max_length=10, choices=TIMELINE_STATUS, default='DONE')
    
    def __str__(self):
        return f"{self.request.id} - {self.step}"
    
    class Meta:
        verbose_name = "Call Request Timeline"
        verbose_name_plural = "Call Request Timelines"

# Construction Models

class ConstructionSite(models.Model):
    CONSTRUCTION_STAGES = [
        ('KOTLOVAN', 'Kotlovan'),
        ('FUNDAMENT', 'Fundament'),
        ('KARKAS_1', 'Karkas 1'),
        ('KARKAS_FULL', 'Karkas Full'),
        ('TOM_YOPISH', 'Tom Yopish'),
        ('PARDOZLASH', 'Pardozlash'),
    ]
    
    SITE_STATUS = [
        ('ON_TRACK', 'On Track'),
        ('WARNING', 'Warning'),
        ('CRITICAL', 'Critical'),
    ]
    
    MISSION_STATUS = [
        ('COMPLETED', 'Completed'),
        ('IN_PROGRESS', 'In Progress'),
        ('PENDING', 'Pending'),
        ('DELAYED', 'Delayed'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=200)
    address = models.CharField(max_length=300)
    camera_url = models.URLField(blank=True)
    contractor_name = models.CharField(max_length=100)
    start_date = models.DateField()
    
    # AI Real-time Data
    current_ai_stage = models.CharField(max_length=20, choices=CONSTRUCTION_STAGES)
    ai_confidence = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], default=90)
    workers_count = models.IntegerField(validators=[MinValueValidator(0)], default=0)
    cranes_count = models.IntegerField(validators=[MinValueValidator(0)], default=0)
    trucks_count = models.IntegerField(validators=[MinValueValidator(0)], default=0)
    
    # Calculated Status
    overall_progress = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], default=0)
    status = models.CharField(max_length=15, choices=SITE_STATUS, default='ON_TRACK')
    
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"Construction Site {self.name}"
    
    class Meta:
        verbose_name = "Construction Site"
        verbose_name_plural = "Construction Sites"


class ConstructionMission(models.Model):
    CONSTRUCTION_STAGES = [
        ('KOTLOVAN', 'Kotlovan'),
        ('FUNDAMENT', 'Fundament'),
        ('KARKAS_1', 'Karkas 1'),
        ('KARKAS_FULL', 'Karkas Full'),
        ('TOM_YOPISH', 'Tom Yopish'),
        ('PARDOZLASH', 'Pardozlash'),
    ]
    
    MISSION_STATUS = [
        ('COMPLETED', 'Completed'),
        ('IN_PROGRESS', 'In Progress'),
        ('PENDING', 'Pending'),
        ('DELAYED', 'Delayed'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    site = models.ForeignKey(ConstructionSite, on_delete=models.CASCADE, related_name='missions')
    stage_name = models.CharField(max_length=100)
    stage_type = models.CharField(max_length=20, choices=CONSTRUCTION_STAGES)
    deadline = models.DateField()
    status = models.CharField(max_length=15, choices=MISSION_STATUS, default='PENDING')
    progress = models.IntegerField(validators=[MinValueValidator(0), MaxValueValidator(100)], default=0)
    
    def __str__(self):
        return f"Mission {self.stage_name} - {self.site.name}"
    
    class Meta:
        verbose_name = "Construction Mission"
        verbose_name_plural = "Construction Missions"


class ConstructionHistory(models.Model):
    site = models.ForeignKey(ConstructionSite, on_delete=models.CASCADE, related_name='history')
    date = models.DateField()
    image_url = models.URLField()
    stage = models.CharField(max_length=20, choices=ConstructionSite.CONSTRUCTION_STAGES)
    
    def __str__(self):
        return f"History {self.date} - {self.site.name}"
    
    class Meta:
        verbose_name = "Construction History"
        verbose_name_plural = "Construction Histories"

# Utility Models

class UtilityNode(models.Model):
    UTILITY_TYPES = [
        ('ELECTRICITY', 'Electricity'),
        ('WATER', 'Water'),
        ('GAS', 'Gas'),
    ]
    
    NODE_STATUS = [
        ('ACTIVE', 'Active'),
        ('OUTAGE', 'Outage'),
        ('WARNING', 'Warning'),
        ('MAINTENANCE', 'Maintenance'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    name = models.CharField(max_length=100)
    mfy = models.CharField(max_length=100)
    utility_type = models.CharField(max_length=15, choices=UTILITY_TYPES)
    status = models.CharField(max_length=15, choices=NODE_STATUS, default='ACTIVE')
    location = models.ForeignKey(Coordinate, on_delete=models.CASCADE)
    active_tickets = models.IntegerField(validators=[MinValueValidator(0)], default=0)
    load = models.FloatField(default=0.0)
    capacity = models.CharField(max_length=50)
    address = models.CharField(max_length=300)
    
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} ({self.utility_type})"
    
    class Meta:
        verbose_name = "Utility Node"
        verbose_name_plural = "Utility Nodes"

# Report Models

class ReportEntry(models.Model):
    REPORT_CATEGORIES = [
        ('CLIMATE', 'Climate'),
        ('WASTE', 'Waste'),
        ('MOISTURE', 'Moisture'),
        ('AIR', 'Air'),
        ('SECURITY', 'Security'),
        ('LIGHT', 'Light'),
        ('CONSTRUCTION', 'Construction'),
        ('TRANSPORT', 'Transport'),
        ('ECO_CONTROL', 'Eco Control'),
        ('OTHER', 'Other'),
    ]
    
    SENSOR_STATUS = [
        ('OPTIMAL', 'Optimal'),
        ('WARNING', 'Warning'),
        ('CRITICAL', 'Critical'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    timestamp = models.DateTimeField(default=timezone.now)
    category = models.CharField(max_length=20, choices=REPORT_CATEGORIES)
    region = models.CharField(max_length=100)
    mfy = models.CharField(max_length=100)
    location_name = models.CharField(max_length=200)
    metric_label = models.CharField(max_length=100)
    value = models.CharField(max_length=100)
    cost_impact = models.CharField(max_length=100, blank=True)
    status = models.CharField(max_length=10, choices=SENSOR_STATUS)
    responsible = models.CharField(max_length=100)
    
    def __str__(self):
        return f"Report {self.id} - {self.category}"
    
    class Meta:
        verbose_name = "Report Entry"
        verbose_name_plural = "Report Entries"

# Notification Models

class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ('INFO', 'Info'),
        ('WARNING', 'Warning'),
        ('CRITICAL', 'Critical'),
    ]
    
    id = models.CharField(max_length=50, primary_key=True)
    title = models.CharField(max_length=200)
    message = models.TextField()
    time = models.DateTimeField(default=timezone.now)
    notification_type = models.CharField(max_length=10, choices=NOTIFICATION_TYPES, default='INFO')
    read = models.BooleanField(default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    
    def __str__(self):
        return f"Notification {self.id} - {self.title}"
    
    class Meta:
        verbose_name = "Notification"
        verbose_name_plural = "Notifications"
