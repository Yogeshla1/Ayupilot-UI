from django.contrib import admin
from .models import Appointment

@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('patient', 'doctor', 'date', 'time', 'status', 'patient_type')
    list_filter = ('status', 'patient_type', 'date')
    search_fields = ('patient__name', 'doctor__user__name', 'condition')
