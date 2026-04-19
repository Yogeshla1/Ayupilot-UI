from django.db import models
from patients.models import Patient
from doctors.models import DoctorProfile

class Appointment(models.Model):
    STATUS_CHOICES = [
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
        ('Completed', 'Completed'),
        ('Rescheduled', 'Rescheduled'),
    ]
    
    PATIENT_TYPE_CHOICES = [
        ('New', 'New'),
        ('Returning', 'Returning'),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='appointments')
    doctor = models.ForeignKey(DoctorProfile, on_delete=models.CASCADE, related_name='appointments')
    date = models.DateField()
    time = models.TimeField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Confirmed')
    patient_type = models.CharField(max_length=20, choices=PATIENT_TYPE_CHOICES, default='Returning')
    condition = models.CharField(max_length=255, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'appointments'
        ordering = ['date', 'time']

    def __str__(self):
        return f"{self.patient.name} - {self.date} {self.time}"
