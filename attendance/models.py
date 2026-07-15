from django.db import models
from students.models import Student
from routes.models import Trip

class Attendance(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='attendance_logs')
    trip = models.ForeignKey(Trip, on_delete=models.CASCADE, related_name='attendance_logs')
    status = models.CharField(
        max_length=20, 
        choices=[('PICKED', 'Picked Up'), ('DROPPED', 'Dropped Off')],
        default='PICKED'
    )
    scanned_at = models.DateTimeField(auto_now_add=True)
    # Kis user ne scan kiya (usually driver ka account ya admin)
    scanned_by = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.student.first_name} - {self.status} on Trip {self.trip_id}"