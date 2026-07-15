from django.contrib import admin
from .models import Bus

@admin.register(Bus)
class BusAdmin(admin.ModelAdmin):
    list_display = ('bus_number', 'model_name', 'capacity', 'gps_device_id', 'status')
    search_fields = ('bus_number', 'model_name')
    list_filter = ('status',)