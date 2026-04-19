from django.db import models
from django.conf import settings

class DoctorProfile(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='doctor_profile')
    specialization = models.CharField(max_length=255, default='General Ayurveda')
    experience = models.PositiveIntegerField(default=0)
    bio = models.TextField(blank=True, null=True)
    availability = models.JSONField(default=dict, blank=True) # e.g., {"Mon": ["09:00", "17:00"]}
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'doctor_profiles'
        verbose_name = 'Doctor Profile'
        verbose_name_plural = 'Doctor Profiles'

    def __str__(self):
        return f"Dr. {self.user.name} - {self.specialization}"

class InsightArticle(models.Model):
    title = models.CharField(max_length=255)
    category = models.CharField(max_length=100)
    condition = models.CharField(max_length=100)
    summary = models.TextField()
    read_time = models.CharField(max_length=50) # e.g. '5 min'
    tag = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'insight_articles'
        ordering = ['-created_at']

    def __str__(self):
        return self.title
