from django.db import models
from patients.models import Patient
from doctors.models import DoctorProfile

class TimelineEvent(models.Model):
    EVENT_TYPES = [
        ('diagnosis', 'Diagnosis'),
        ('treatment', 'Treatment'),
        ('progress', 'Progress'),
        ('lab', 'Lab'),
        ('prescription', 'Prescription'),
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='timeline')
    doctor = models.ForeignKey(DoctorProfile, on_delete=models.CASCADE, related_name='events')
    date = models.DateField(auto_now_add=True)
    type = models.CharField(max_length=20, choices=EVENT_TYPES)
    title = models.CharField(max_length=255)
    description = models.TextField()
    medicines = models.JSONField(default=list, blank=True) # List of strings or objects
    lab_values = models.JSONField(default=dict, blank=True) # Dict of key-val pairs
    
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'patient_timeline'
        ordering = ['-date', '-created_at']

    def __str__(self):
        return f"{self.patient.name} - {self.type} - {self.date}"
