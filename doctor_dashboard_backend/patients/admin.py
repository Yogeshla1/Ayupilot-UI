from django.contrib import admin
from .models import Patient

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ('name', 'age', 'gender', 'phone', 'dosha', 'primary_condition')
    list_filter = ('gender', 'dosha')
    search_fields = ('name', 'phone', 'email')
