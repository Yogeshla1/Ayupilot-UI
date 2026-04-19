from rest_framework import serializers
from .models import Patient

class PatientSerializer(serializers.ModelSerializer):
    total_visits = serializers.ReadOnlyField()
    last_visit = serializers.ReadOnlyField()
    
    class Meta:
        model = Patient
        fields = '__all__'
