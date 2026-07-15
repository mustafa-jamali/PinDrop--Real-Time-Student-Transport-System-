from django.db import models
from buses.models import Bus
from drivers.models import Driver

class Route(models.Model):
    name = models.CharField(max_length=100) # e.g., "Route A - Latifabad"
    description = models.TextField(blank=True, null=True)
    start_point = models.CharField(max_length=100)
    end_point = models.CharField(max_length=100)
    distance = models.FloatField(help_text="Distance in KM")

    def __str__(self):
        return self.name

class RouteStop(models.Model):
    route = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='stops')
    name = models.CharField(max_length=100)
    lat = models.FloatField()
    lng = models.FloatField()
    order = models.IntegerField(help_text="Stop sequence order (e.g., 1, 2, 3...)")

    class Meta:
        ordering = ['order']

    def __str__(self):
        return f"{self.route.name} - {self.name} (Stop {self.order})"

class Trip(models.Model):
    class TripType(models.TextChoices):
        PICKUP = 'PICKUP', 'Morning Pickup'
        DROP = 'DROP', 'Evening Drop'

    bus = models.ForeignKey(Bus, on_delete=models.CASCADE)
    route = models.ForeignKey(Route, on_delete=models.CASCADE)
    driver = models.ForeignKey(Driver, on_delete=models.CASCADE)
    date = models.DateField(auto_now_add=True)
    trip_type = models.CharField(max_length=10, choices=TripType.choices)
    start_time = models.DateTimeField(blank=True, null=True)
    end_time = models.DateTimeField(blank=True, null=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"Trip {self.id} - {self.route.name} ({self.get_trip_type_display()})"