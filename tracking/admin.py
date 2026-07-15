from django.contrib import admin
from .models import BusLocation

@admin.register(BusLocation)
class BusLocationAdmin(admin.ModelAdmin):
    list_display = ('trip', 'latitude', 'longitude', 'speed', 'timestamp')
    list_filter = ('trip', 'timestamp')