from rest_framework import viewsets, permissions, views
from rest_framework.response import Response
from .models import DoctorProfile, InsightArticle
from .serializers import DoctorProfileSerializer, InsightArticleSerializer
from patients.models import Patient
from appointments.models import Appointment
from django.utils import timezone
from django.db.models import Count

class DoctorProfileViewSet(viewsets.ModelViewSet):
    queryset = DoctorProfile.objects.all()
    serializer_class = DoctorProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.queryset.filter(user=self.request.user)

class InsightArticleViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = InsightArticle.objects.all()
    serializer_class = InsightArticleSerializer
    permission_classes = [permissions.IsAuthenticated]

class DashboardStatsView(views.APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        today = timezone.now().date()
        
        total_patients = Patient.objects.count()
        appointments_today = Appointment.objects.filter(date=today).count()
        pending_appointments = Appointment.objects.filter(status='Confirmed').count()
        
        # Stats by condition for a chart maybe
        condition_stats = Patient.objects.values('primary_condition').annotate(count=Count('id')).order_by('-count')[:5]
        
        # Recent appointments
        recent_appointments = Appointment.objects.select_related('patient').order_by('-date', '-time')[:5]
        
        return Response({
            "summary": {
                "total_patients": total_patients,
                "appointments_today": appointments_today,
                "pending_appointments": pending_appointments,
                "completed_sessions": Appointment.objects.filter(status='Completed').count()
            },
            "condition_distribution": condition_stats,
            "recent_activity": [
                {
                    "id": a.id,
                    "patient": a.patient.name,
                    "time": a.time,
                    "status": a.status,
                    "type": a.patient_type
                } for a in recent_appointments
            ]
        })
