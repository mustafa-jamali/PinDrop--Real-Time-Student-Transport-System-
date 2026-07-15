from django.urls import path
from . import views

urlpatterns = [
    path('api/location/update/', views.update_location_api, name='update_location_api'),
    path('driver/dashboard/', views.driver_dashboard_view, name='driver_dashboard'), # Naya path

    path('tracker/<int:trip_id>/', views.student_tracker_view, name='student_tracker'),
    path('api/location/latest/<int:trip_id>/', views.get_latest_location_api, name='get_latest_location'),

]