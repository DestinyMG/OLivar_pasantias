from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ReporteTecnicoViewSet

router = DefaultRouter()
router.register(r'reportes', ReporteTecnicoViewSet, basename='reporte-tecnico')

urlpatterns = [
    path('', include(router.urls)),
]
