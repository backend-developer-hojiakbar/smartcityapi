from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import *

router = DefaultRouter()
router.register(r'regions', RegionViewSet)
router.register(r'districts', DistrictViewSet)
router.register(r'organizations', OrganizationViewSet)
router.register(r'moisture-sensors', MoistureSensorViewSet)
router.register(r'air-sensors', AirSensorViewSet)
router.register(r'sos-columns', SOSColumnViewSet)
router.register(r'eco-violations', EcoViolationViewSet)
router.register(r'waste-bins', WasteBinViewSet)
router.register(r'trucks', TruckViewSet)
router.register(r'truck-tasks', TruckTaskViewSet)
router.register(r'facilities', FacilityViewSet)
router.register(r'buses', BusViewSet)
router.register(r'call-requests', CallRequestViewSet)
router.register(r'construction-sites', ConstructionSiteViewSet)
router.register(r'utility-nodes', UtilityNodeViewSet)
router.register(r'report-entries', ReportEntryViewSet)
router.register(r'notifications', NotificationViewSet)

urlpatterns = [
    path('api/', include(router.urls)),
    path('api/dashboard-stats/', dashboard_stats, name='dashboard-stats'),
    path('api/recent-notifications/', recent_notifications, name='recent-notifications'),
    path('api/user-info/', user_info, name='user_info'),
]