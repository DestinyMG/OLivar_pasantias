from django.contrib import admin

# Register your models here.

from .models import ReporteTecnico

@admin.register(ReporteTecnico)
class ReporteTecnicoAdmin(admin.ModelAdmin):
    list_display = ('codigo', 'nombre', 'tipo', 'estado', 'fecha_creacion')
    list_filter = ('estado', 'tipo')
    search_fields = ('codigo', 'nombre', 'tipo')
