from rest_framework import serializers
from .models import TimelineEvent
from patients.serializers import PatientSerializer
from doctors.serializers import DoctorProfileSerializer

class TimelineEventSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimelineEvent
        fields = '__all__'
