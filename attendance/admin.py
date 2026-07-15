from django.contrib import admin
from .models import Attendance

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('student', 'trip', 'status', 'scanned_at', 'scanned_by')
    list_filter = ('status', 'scanned_at')
    search_fields = ('student__first_name', 'student__last_name', 'trip__id')