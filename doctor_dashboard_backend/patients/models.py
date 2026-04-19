from django.db import models

class Patient(models.Model):
    GENDER_CHOICES = [
        ('Male', 'Male'),
        ('Female', 'Female'),
        ('Other', 'Other'),
    ]

    name = models.CharField(max_length=255)
    age = models.PositiveIntegerField()
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    blood_group = models.CharField(max_length=5, blank=True, null=True)
    dosha = models.CharField(max_length=50, blank=True, null=True) # e.g., Vata-Pitta
    primary_condition = models.CharField(max_length=255)
    conditions = models.JSONField(default=list, blank=True) # List of conditions
    avatar_text = models.CharField(max_length=5, blank=True, null=True) # e.g., 'RP'
    
    # These could be calculated or stored
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'patients'
        ordering = ['-created_at']

    def __str__(self):
        return self.name

    @property
    def total_visits(self):
        return self.appointments.filter(status='Completed').count()

    @property
    def last_visit(self):
        last_apt = self.appointments.filter(status='Completed').order_by('-date', '-time').first()
        return last_apt.date if last_apt else None
