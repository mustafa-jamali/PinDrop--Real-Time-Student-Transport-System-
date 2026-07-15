from django.db import models
from django.conf import settings
from buses.models import Bus

class Driver(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, limit_choices_to={'role': 'DRIVER'})
    license_no = models.CharField(max_length=50)
    phone = models.CharField(max_length=15)
    assigned_bus = models.ForeignKey(Bus, on_delete=models.SET_NULL, null=True, blank=True, related_name='driver')

    def __str__(self):
        return f"{self.user.username} - {self.license_no}"