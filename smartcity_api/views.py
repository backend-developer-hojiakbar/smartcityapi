from rest_framework import viewsets, generics, status
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import *
from .serializers import *

# Core Views

class RegionViewSet(viewsets.ModelViewSet):
    queryset = Region.objects.all()
    serializer_class = RegionSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['name']
    search_fields = ['name']
    ordering_fields = ['name']

class DistrictViewSet(viewsets.ModelViewSet):
    queryset = District.objects.select_related('region').all()
    serializer_class = DistrictSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['region__id', 'name']
    search_fields = ['name']
    ordering_fields = ['name']

class OrganizationViewSet(viewsets.ModelViewSet):
    queryset = Organization.objects.select_related('region', 'district').all()
    serializer_class = OrganizationSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['region__id', 'district__id', 'org_type']
    search_fields = ['name']
    ordering_fields = ['name', 'created_at']

# Device and Sensor Views

class MoistureSensorViewSet(viewsets.ModelViewSet):
    queryset = MoistureSensor.objects.select_related('location', 'device_health').all()
    serializer_class = MoistureSensorSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['region', 'mfy', 'status']
    search_fields = ['region', 'mfy']
    ordering_fields = ['level', 'created_at', 'updated_at']

class AirSensorViewSet(viewsets.ModelViewSet):
    queryset = AirSensor.objects.select_related('location', 'device_health').all()
    serializer_class = AirSensorSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['mfy', 'status']
    search_fields = ['name', 'mfy']
    ordering_fields = ['aqi', 'last_update']

class SOSColumnViewSet(viewsets.ModelViewSet):
    queryset = SOSColumn.objects.select_related('location', 'device_health').all()
    serializer_class = SOSColumnSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['mfy', 'status']
    search_fields = ['name', 'mfy']
    ordering_fields = ['last_test', 'created_at', 'updated_at']

class EcoViolationViewSet(viewsets.ModelViewSet):
    queryset = EcoViolation.objects.all()
    serializer_class = EcoViolationSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'detected_object', 'mfy']
    search_fields = ['location_name', 'mfy']
    ordering_fields = ['timestamp', 'confidence']

# Waste Management Views

class WasteBinViewSet(viewsets.ModelViewSet):
    queryset = WasteBin.objects.select_related('location', 'device_health').all()
    serializer_class = WasteBinSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['mfy', 'is_full', 'stream_type']
    search_fields = ['address', 'mfy']
    ordering_fields = ['fill_level', 'last_analysis', 'created_at', 'updated_at']

class TruckViewSet(viewsets.ModelViewSet):
    queryset = Truck.objects.select_related('location').all()
    serializer_class = TruckSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status']
    search_fields = ['driver_name', 'plate_number']
    ordering_fields = ['fuel_level', 'created_at', 'updated_at']

class TruckTaskViewSet(viewsets.ModelViewSet):
    queryset = TruckTask.objects.select_related('bin', 'truck', 'location').all()
    serializer_class = TruckTaskSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['priority', 'completed', 'truck__id', 'bin__id']
    search_fields = ['address']
    ordering_fields = ['timestamp']

# Facility Management Views

class FacilityViewSet(viewsets.ModelViewSet):
    queryset = Facility.objects.prefetch_related('boilers__rooms', 'boilers__device_health').all()
    serializer_class = FacilitySerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['facility_type', 'mfy', 'overall_status']
    search_fields = ['name', 'mfy']
    ordering_fields = ['energy_usage', 'efficiency_score', 'created_at', 'updated_at']

# Transport Views

class BusViewSet(viewsets.ModelViewSet):
    queryset = Bus.objects.select_related('location').all()
    serializer_class = BusSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'route_number']
    search_fields = ['route_number', 'plate_number', 'driver_name']
    ordering_fields = ['speed', 'passengers', 'updated_at']

# Call Center Views

class CallRequestViewSet(viewsets.ModelViewSet):
    queryset = CallRequest.objects.select_related('location').prefetch_related('timeline').all()
    serializer_class = CallRequestSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'status', 'priority', 'sentiment']
    search_fields = ['citizen_name', 'phone', 'address']
    ordering_fields = ['timestamp', 'priority', 'created_at', 'updated_at']

# Construction Views

class ConstructionSiteViewSet(viewsets.ModelViewSet):
    queryset = ConstructionSite.objects.prefetch_related('missions', 'history').all()
    serializer_class = ConstructionSiteSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['status', 'current_ai_stage']
    search_fields = ['name', 'address', 'contractor_name']
    ordering_fields = ['overall_progress', 'start_date', 'updated_at']

# Utility Views

class UtilityNodeViewSet(viewsets.ModelViewSet):
    queryset = UtilityNode.objects.select_related('location').all()
    serializer_class = UtilityNodeSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['utility_type', 'status', 'mfy']
    search_fields = ['name', 'mfy', 'address']
    ordering_fields = ['load', 'active_tickets', 'updated_at']

# Report and Notification Views

class ReportEntryViewSet(viewsets.ModelViewSet):
    queryset = ReportEntry.objects.all()
    serializer_class = ReportEntrySerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['category', 'region', 'status']
    search_fields = ['location_name', 'metric_label']
    ordering_fields = ['timestamp']

class NotificationViewSet(viewsets.ModelViewSet):
    queryset = Notification.objects.all()
    serializer_class = NotificationSerializer
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    filterset_fields = ['notification_type', 'read', 'user__id']
    search_fields = ['title', 'message']
    ordering_fields = ['time']

# Custom API Views

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def user_info(request):
    """
    Get current user information including role
    """
    is_superuser = request.user.is_superuser
    user_data = {
        'username': request.user.username,
        'is_superuser': is_superuser,
        'role': 'SUPERADMIN' if is_superuser else 'ADMIN'  # Superusers get SUPERADMIN role
    }
    return Response(user_data)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dashboard_stats(request):
    """
    Get dashboard statistics
    """
    stats = {
        'total_regions': Region.objects.count(),
        'total_districts': District.objects.count(),
        'total_organizations': Organization.objects.count(),
        'total_users': User.objects.count(),
        'active_users': User.objects.filter(is_active=True).count(),
        'total_moisture_sensors': MoistureSensor.objects.count(),
        'total_air_sensors': AirSensor.objects.count(),
        'total_waste_bins': WasteBin.objects.count(),
        'total_trucks': Truck.objects.count(),
        'total_buses': Bus.objects.count(),
        'total_facilities': Facility.objects.count(),
        'total_construction_sites': ConstructionSite.objects.count(),
        'total_utility_nodes': UtilityNode.objects.count(),
        'total_call_requests': CallRequest.objects.count(),
        'total_eco_violations': EcoViolation.objects.count(),
        'total_sos_columns': SOSColumn.objects.count(),
    }
    return Response(stats)

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def recent_notifications(request):
    """
    Get recent notifications for the authenticated user
    """
    notifications = Notification.objects.filter(user=request.user).order_by('-time')[:10]
    serializer = NotificationSerializer(notifications, many=True)
    return Response(serializer.data)