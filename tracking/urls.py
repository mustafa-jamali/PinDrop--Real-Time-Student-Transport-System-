from django.urls import path
from . import views

urlpatterns = [
    path('api/location/update/', views.update_location_api, name='update_location_api'),
    
    # Ye dono paths check karein ke urls.py mein add hain ya nahi
    path('driver/login/', views.driver_login_view, name='driver_login'),
    path('driver/logout/', views.driver_logout_view, name='driver_logout'),
    
    path('driver/dashboard/', views.driver_dashboard_view, name='driver_dashboard'),
    path('tracker/<int:trip_id>/', views.student_tracker_view, name='student_tracker'),
    path('api/location/latest/<int:trip_id>/', views.get_latest_location_api, name='get_latest_location'),

    path('parent/login/', views.parent_login_view, name='parent_login'),
    path('parent/dashboard/', views.parent_dashboard_view, name='parent_dashboard'),

    path('admin/analytics/', views.admin_dashboard_view, name='admin_analytics_dashboard'),
]