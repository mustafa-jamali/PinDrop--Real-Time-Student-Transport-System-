from django.contrib import admin
from .models import Driver

@admin.register(Driver)
class DriverAdmin(admin.ModelAdmin):
    list_display = ('user', 'license_no', 'phone', 'assigned_bus')
    search_fields = ('user__username', 'license_no', 'phone')