import os
import qrcode
from io import BytesIO
from django.core.files import File
from django.db import models
from django.conf import settings

class Student(models.Model):
    class GenderChoices(models.TextChoices):
        MALE = 'M', 'Male'
        FEMALE = 'F', 'Female'
        OTHER = 'O', 'Other'

    # User table se link (agar student ka apna login ho, warna direct details)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    dob = models.DateField(verbose_name="Date of Birth")
    gender = models.CharField(max_length=1, choices=GenderChoices.choices)
    student_class = models.CharField(max_length=20, verbose_name="Class/Grade")
    section = models.CharField(max_length=10)
    
    # Parent mapping (accounts.User model se link jiska role PARENT ho)
    parent = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name='children',
        limit_choices_to={'role': 'PARENT'}
    )
    
    photo = models.ImageField(upload_to='students/photos/', blank=True, null=True)
    qr_code = models.ImageField(upload_to='students/qrcodes/', blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.student_class}-{self.section})"

    # Save method ko override kar rahe hain taake QR Code auto-generate ho sake
    def save(self, *args, **kwargs):
        # Pehle basic fields save karte hain taake primary key (id) mil jaye agar naya student ho
        is_new = self.pk is None
        super().save(*args, **kwargs)

        if is_new or not self.qr_code:
            # QR code mein student ki unique ID ya data encode karenge
            qr_data = f"PinDrop-Student-ID: {self.id}"
            qr = qrcode.QRCode(version=1, box_size=10, border=5)
            qr.add_data(qr_data)
            qr.make(fit=True)

            img = qr.make_image(fill_color="black", back_color="white")
            
            # Image ko Django ke FileField mein save karne ka tarika
            buffer = BytesIO()
            img.save(buffer, format="PNG")
            filename = f"student_{self.id}_qr.png"
            
            self.qr_code.save(filename, File(buffer), save=False)
            # Dobara save karenge taake sirf qr_code field update ho jaye
            super().save(update_fields=['qr_code'])