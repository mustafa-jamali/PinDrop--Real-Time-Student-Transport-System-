from django.db import models
from routes.models import Trip

class BusLocation(models.Model):
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='location_history')
    latitude = models.FloatField()
    longitude = models.FloatField()
    speed = models.FloatField(default=0.0, help_text="Speed in km/h")
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-timestamp'] # Latest location hamesha pehle aayegi

    def __str__(self):
        return f"Trip {self.trip.id} - Lat: {self.latitude}, Lng: {self.longitude} at {self.timestamp}"