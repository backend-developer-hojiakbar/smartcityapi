from rest_framework import serializers
from .models import (
    Region, District, Organization, UserProfile,
    DeviceHealth, Coordinate, MoistureSensor, AirSensor,
    SOSColumn, EcoViolation, WasteBin, Truck, TruckTask,
    Facility, Boiler, Room, Bus, CallRequest, CallRequestTimeline,
    ConstructionSite, ConstructionMission, ConstructionHistory,
    UtilityNode, ReportEntry, Notification
)

class CoordinateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Coordinate
        fields = ['id', 'lat', 'lng']

class DeviceHealthSerializer(serializers.ModelSerializer):
    class Meta:
        model = DeviceHealth
        fields = ['id', 'battery_level', 'signal_strength', 'last_ping', 'firmware_version', 'is_online']

class RegionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Region
        fields = ['id', 'name', 'image']

class DistrictSerializer(serializers.ModelSerializer):
    region = RegionSerializer(read_only=True)
    
    class Meta:
        model = District
        fields = ['id', 'name', 'region', 'center_lat', 'center_lng']

class OrganizationSerializer(serializers.ModelSerializer):
    region = RegionSerializer(read_only=True)
    district = DistrictSerializer(read_only=True)
    
    regionId = serializers.CharField(write_only=True, required=False)
    districtId = serializers.CharField(write_only=True, required=False)
    
    class Meta:
        model = Organization
        fields = ['id', 'name', 'org_type', 'region', 'district', 'login', 'password', 'center_lat', 'center_lng', 'enabled_modules', 'created_at', 'updated_at', 'regionId', 'districtId']
    
    def _map_region_id(self, frontend_region_id):
        # Map frontend region IDs to backend region IDs
        if not frontend_region_id:
            return frontend_region_id
        
        # Mapping from frontend IDs to backend IDs
        region_mapping = {
            'TASHKENT_CITY': 'tashkent',
            'TASHKENT_REGION': 'tashkent',  # If region is the same
            'SAMARKAND': 'samarkand',
            'BUKHARA': 'bukhara',
            'FERGANA': 'fergana',
            'ANDIJAN': 'andijan',
            'NAMANGAN': 'namangan',
            'KHOREZM': 'khorezm',
            'KARAKALPAKSTAN': 'karakalpakstan',
            'NAVOIY': 'navoiy',
            'QASHQADARYO': 'qashqadaryo',
            'SURXONDARYO': 'surxondaryo',
            'JIZZAX': 'jizzax',
            'SIRDARYO': 'sirdaryo',
        }
        
        return region_mapping.get(frontend_region_id, frontend_region_id)
    
    def _map_district_id(self, frontend_district_id):
        # Map frontend district IDs to backend district IDs
        if not frontend_district_id:
            return frontend_district_id
        
        # Mapping from frontend IDs to backend IDs
        district_mapping = {
            'CHILANZAR': 'chilonzor',
            'YUNUSABAD': 'yunusabad',
            'MIRZO_ULUGBEK': 'mirzo_ulugbek',
            'YASHNOBOD': 'yashnobod',
            'SHAYXONTOHUR': 'shayxontohur',
            'SERGELI': 'sergeli',
            'NURAFSHON': 'nurafshon',
            'CHIRCHIQ': 'chirchiq',
            'OLMALIQ': 'olmalik',
            'ANGREN': 'angren',
            'BOSTONLIQ': 'bostonlik',
            'FERGANA_CITY': 'fergana_center',
            'MARGILAN': 'margilon',
            'KOKAND': 'kokand',
            'QUVA': 'quva',
            'Rishton': 'rishton',
            'ANDIJAN_CITY': 'andijan_center',
            'ASAKA': 'asaka',
            'SHAHRIXON': 'shahrixon',
            'XONOBOD': 'xonobod',
            'NAMANGAN_CITY': 'namangan_center',
            'CHUST': 'chust',
            'KOSONSOY': 'kosonsoy',
            'SAMARKAND_CITY': 'samarkand_center',
            'URGUT': 'urgut',
            'KATTAQORGON': 'kattaqorgon',
            'BUKHARA_CITY': 'bukhara_center',
            'GIJDUVON': 'gijduvon',
            'KOGON': 'kogon',
            'URGANCH': 'urganch',
            'KHIVA': 'khiva',
            'HAVOROS': 'hazorasp',
            'NUKUS': 'nukus',
            'MOYNAQ': 'moynaq',
            'KUNGRAD': 'kogonrot',
            'BERUNIY': 'beruniy',
            'NAVOIY_CITY': 'navoiy_center',
            'ZARAFSHON': 'zarafshon',
            'NUROTA': 'nurota',
            'QARSHI': 'qarshi',
            'SHAHRISABZ': 'shahrisabz',
            'KITOB': 'kitob',
            'TERMIZ': 'termiz',
            'DENOV': 'denov',
            'BOYSUN': 'boysun',
            'JIZZAX_CITY': 'jizzax_center',
            'ZOMIN': 'zomin',
            'GULISTON': 'guliston',
            'YANGIYER': 'yangiyer',
            'SIRADARYO_CITY': 'sirdaryo_center',
        }
        
        return district_mapping.get(frontend_district_id, frontend_district_id)
    
    def create(self, validated_data):
        # Extract region and district IDs from the validated data
        # The frontend sends regionId and districtId, but backend expects region and district objects
        region_id = validated_data.pop('regionId', None)
        district_id = validated_data.pop('districtId', None)
        
        # Map frontend IDs to backend IDs if needed
        region_id = self._map_region_id(region_id)
        district_id = self._map_district_id(district_id)
        
        # Get the actual region and district objects
        region = None
        district = None
        
        if region_id:
            try:
                region = Region.objects.get(id=region_id)
                validated_data['region'] = region
            except Region.DoesNotExist:
                raise serializers.ValidationError({'regionId': ['Region does not exist.']})
        
        if district_id:
            try:
                district = District.objects.get(id=district_id)
                validated_data['district'] = district
            except District.DoesNotExist:
                raise serializers.ValidationError({'districtId': ['District does not exist.']})
        
        # Map 'type' from frontend to 'org_type' for backend
        org_type = validated_data.pop('type', None)
        if org_type:
            validated_data['org_type'] = org_type
        
        # Create the organization with the proper fields
        organization = Organization.objects.create(**validated_data)
        return organization
    
    def update(self, instance, validated_data):
        # Handle updates similar to create
        region_id = validated_data.pop('regionId', None)
        district_id = validated_data.pop('districtId', None)
        
        # Map frontend IDs to backend IDs if needed
        region_id = self._map_region_id(region_id)
        district_id = self._map_district_id(district_id)
        
        if region_id:
            try:
                region = Region.objects.get(id=region_id)
                instance.region = region
            except Region.DoesNotExist:
                raise serializers.ValidationError({'regionId': ['Region does not exist.']})
        
        if district_id:
            try:
                district = District.objects.get(id=district_id)
                instance.district = district
            except District.DoesNotExist:
                raise serializers.ValidationError({'districtId': ['District does not exist.']})
        
        # Map 'type' from frontend to 'org_type' for backend
        org_type = validated_data.pop('type', None)
        if org_type:
            validated_data['org_type'] = org_type
        
        # Update other fields
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        instance.save()
        return instance

class UserProfileSerializer(serializers.ModelSerializer):
    organization = OrganizationSerializer(read_only=True)
    
    class Meta:
        model = UserProfile
        fields = ['id', 'user', 'organization', 'role', 'phone', 'created_at']

class MoistureSensorSerializer(serializers.ModelSerializer):
    location = CoordinateSerializer()
    device_health = DeviceHealthSerializer()
    
    class Meta:
        model = MoistureSensor
        fields = ['id', 'location', 'level', 'status', 'region', 'mfy', 'device_health', 'created_at', 'updated_at']

class AirSensorSerializer(serializers.ModelSerializer):
    location = CoordinateSerializer()
    device_health = DeviceHealthSerializer()
    
    class Meta:
        model = AirSensor
        fields = ['id', 'name', 'location', 'mfy', 'aqi', 'pm25', 'pm10', 'co2', 'no2', 'o3', 'status', 'last_update', 'device_health']

class SOSColumnSerializer(serializers.ModelSerializer):
    location = CoordinateSerializer()
    device_health = DeviceHealthSerializer()
    
    class Meta:
        model = SOSColumn
        fields = ['id', 'name', 'location', 'mfy', 'status', 'camera_url', 'last_test', 'device_health', 'created_at', 'updated_at']

class EcoViolationSerializer(serializers.ModelSerializer):
    class Meta:
        model = EcoViolation
        fields = ['id', 'timestamp', 'location_name', 'mfy', 'image_url', 'detected_object', 'confidence', 'status', 
                  'face_id', 'match_score', 'estimated_age', 'gender', 'offender_name', 'face_image_url']

class WasteBinSerializer(serializers.ModelSerializer):
    location = CoordinateSerializer()
    device_health = DeviceHealthSerializer()
    
    class Meta:
        model = WasteBin
        fields = ['id', 'location', 'address', 'mfy', 'fill_level', 'fill_rate', 'last_analysis', 'image_url', 
                  'camera_url', 'stream_type', 'is_full', 'assigned_driver_id', 'device_health', 'created_at', 'updated_at']

class TruckSerializer(serializers.ModelSerializer):
    location = CoordinateSerializer()
    
    class Meta:
        model = Truck
        fields = ['id', 'driver_name', 'location', 'status', 'fuel_level', 'phone', 'plate_number', 
                  'gps_device_id', 'gps_protocol', 'gps_status', 'gps_last_signal', 'created_at', 'updated_at']

class TruckTaskSerializer(serializers.ModelSerializer):
    bin = WasteBinSerializer()
    truck = TruckSerializer()
    location = CoordinateSerializer()
    
    class Meta:
        model = TruckTask
        fields = ['id', 'bin', 'truck', 'address', 'location', 'image_url', 'timestamp', 'priority', 'completed', 'completed_at']

class RoomSerializer(serializers.ModelSerializer):
    class Meta:
        model = Room
        fields = ['id', 'name', 'temperature', 'target_temp', 'status']

class BoilerSerializer(serializers.ModelSerializer):
    rooms = RoomSerializer(many=True, read_only=True)
    device_health = DeviceHealthSerializer()
    
    class Meta:
        model = Boiler
        fields = ['id', 'name', 'temperature', 'target_temp', 'status', 'rooms', 'device_health', 'created_at', 'updated_at']

class FacilitySerializer(serializers.ModelSerializer):
    boilers = BoilerSerializer(many=True, read_only=True)
    
    class Meta:
        model = Facility
        fields = ['id', 'name', 'facility_type', 'mfy', 'overall_status', 'energy_usage', 'efficiency_score', 
                  'manager_name', 'last_maintenance', 'boilers', 'created_at', 'updated_at']

class BusSerializer(serializers.ModelSerializer):
    location = CoordinateSerializer()
    
    class Meta:
        model = Bus
        fields = ['id', 'route_number', 'plate_number', 'location', 'bearing', 'status', 'passengers', 'speed', 
                  'next_stop', 'driver_name', 'fuel_level', 'engine_temp', 'rpm', 'door_status', 'ac_status', 
                  'cabin_temp', 'driver_heart_rate', 'driver_fatigue_level', 'front_camera_url', 'driver_camera_url', 
                  'cabin_camera_url', 'created_at', 'updated_at']

class CallRequestTimelineSerializer(serializers.ModelSerializer):
    class Meta:
        model = CallRequestTimeline
        fields = ['id', 'step', 'timestamp', 'actor', 'status']

class CallRequestSerializer(serializers.ModelSerializer):
    location = CoordinateSerializer(allow_null=True)
    timeline = CallRequestTimelineSerializer(many=True, read_only=True)
    
    class Meta:
        model = CallRequest
        fields = ['id', 'citizen_name', 'phone', 'transcript', 'audio_url', 'timestamp', 'category', 'sentiment', 
                  'priority', 'status', 'assigned_org', 'deadline', 'address', 'location', 'ai_summary', 'keywords', 
                  'citizen_trust_score', 'timeline', 'created_at', 'updated_at']

class ConstructionHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ConstructionHistory
        fields = ['id', 'date', 'image_url', 'stage']

class ConstructionMissionSerializer(serializers.ModelSerializer):
    class Meta:
        model = ConstructionMission
        fields = ['id', 'stage_name', 'stage_type', 'deadline', 'status', 'progress']

class ConstructionSiteSerializer(serializers.ModelSerializer):
    missions = ConstructionMissionSerializer(many=True, read_only=True)
    history = ConstructionHistorySerializer(many=True, read_only=True)
    
    class Meta:
        model = ConstructionSite
        fields = ['id', 'name', 'address', 'camera_url', 'contractor_name', 'start_date', 'current_ai_stage', 
                  'ai_confidence', 'workers_count', 'cranes_count', 'trucks_count', 'overall_progress', 'status', 
                  'missions', 'history', 'created_at', 'updated_at']

class UtilityNodeSerializer(serializers.ModelSerializer):
    location = CoordinateSerializer()
    
    class Meta:
        model = UtilityNode
        fields = ['id', 'name', 'mfy', 'utility_type', 'status', 'location', 'active_tickets', 'load', 'capacity', 'address', 'created_at', 'updated_at']

class ReportEntrySerializer(serializers.ModelSerializer):
    class Meta:
        model = ReportEntry
        fields = ['id', 'timestamp', 'category', 'region', 'mfy', 'location_name', 'metric_label', 'value', 'cost_impact', 'status', 'responsible']

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = ['id', 'title', 'message', 'time', 'notification_type', 'read', 'user']