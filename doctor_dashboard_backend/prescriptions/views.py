from rest_framework import viewsets, permissions
from .models import TimelineEvent
from .serializers import TimelineEventSerializer

class TimelineEventViewSet(viewsets.ModelViewSet):
    queryset = TimelineEvent.objects.all()
    serializer_class = TimelineEventSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        patient_id = self.request.query_params.get('patient_id')
        if patient_id:
            return self.queryset.filter(patient_id=patient_id)
        return self.queryset
