from django.contrib import admin
from .models import TimelineEvent

@admin.register(TimelineEvent)
class TimelineEventAdmin(admin.ModelAdmin):
    list_display = ('patient', 'type', 'title', 'date')
    list_filter = ('type', 'date')
    search_fields = ('patient__name', 'title', 'description')
