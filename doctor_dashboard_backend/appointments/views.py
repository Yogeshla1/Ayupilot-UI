from rest_framework import viewsets, permissions, filters
from django_filters.rest_framework import DjangoFilterBackend
from .models import Appointment
from .serializers import AppointmentSerializer

class AppointmentViewSet(viewsets.ModelViewSet):
    queryset = Appointment.objects.all()
    serializer_class = AppointmentSerializer
    permission_classes = [permissions.IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['status', 'date', 'patient_type']
    search_fields = ['patient__name', 'condition']
    
    def get_queryset(self):
        # Allow doctors to see only their appointments
        user = self.request.user
        if user.role == 'doctor':
            return self.queryset.filter(doctor__user=user)
        return self.queryset
