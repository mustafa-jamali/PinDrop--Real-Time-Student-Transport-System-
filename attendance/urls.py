
from django.urls import path
from . import views

urlpatterns = [
    path('scanner/', views.QR_scanner_view, name='qr_scanner'),
    path('api/mark/', views.mark_attendance_api, name='mark_attendance_api'),
]