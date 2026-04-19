from rest_framework import serializers
from .models import DoctorProfile, InsightArticle
from users.serializers import UserSerializer

class DoctorProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    
    class Meta:
        model = DoctorProfile
        fields = '__all__'

class InsightArticleSerializer(serializers.ModelSerializer):
    class Meta:
        model = InsightArticle
        fields = '__all__'
