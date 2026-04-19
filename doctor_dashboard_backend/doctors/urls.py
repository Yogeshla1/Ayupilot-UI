from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DoctorProfileViewSet, InsightArticleViewSet, DashboardStatsView

router = DefaultRouter()
router.register(r'profile', DoctorProfileViewSet, basename='doctor-profile')
router.register(r'insights', InsightArticleViewSet, basename='insights')

urlpatterns = [
    path('', include(router.urls)),
    path('dashboard/', DashboardStatsView.as_view(), name='dashboard-stats'),
]
