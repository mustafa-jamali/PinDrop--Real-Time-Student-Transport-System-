from django.contrib import admin
from .models import Route, RouteStop, Trip

# Route ke andar hi stops add karne ke liye inline view
class RouteStopInline(admin.TabularInline):
    model = RouteStop
    extra = 2 # By default 2 blank rows show hongi

@admin.register(Route)
class RouteAdmin(admin.ModelAdmin):
    list_display = ('name', 'start_point', 'end_point', 'distance')
    inlines = [RouteStopInline]

@admin.register(Trip)
class TripAdmin(admin.ModelAdmin):
    list_display = ('id', 'route', 'bus', 'driver', 'trip_type', 'is_active', 'date')
    list_filter = ('trip_type', 'is_active', 'date')