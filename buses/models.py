from django.db import models

class Bus(models.Model):
    bus_number = models.CharField(max_length=20, unique=True)
    capacity = models.IntegerField()
    model_name = models.CharField(max_length=50)
    gps_device_id = models.CharField(max_length=50, blank=True, null=True)
    status = models.BooleanField(default=True) # Active/Inactive

    def __str__(self):
        return f"Bus {self.bus_number}"