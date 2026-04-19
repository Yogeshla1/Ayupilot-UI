from django.contrib import admin
from .models import DoctorProfile, InsightArticle

@admin.register(DoctorProfile)
class DoctorProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'specialization', 'experience')
    search_fields = ('user__name', 'specialization')

@admin.register(InsightArticle)
class InsightArticleAdmin(admin.ModelAdmin):
    list_display = ('title', 'category', 'condition', 'read_time')
    list_filter = ('category', 'tag')
    search_fields = ('title', 'summary')
