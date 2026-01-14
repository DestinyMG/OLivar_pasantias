from django.contrib import admin
from .models import UserLogin

@admin.register(UserLogin)
class UserLoginAdmin(admin.ModelAdmin):
    list_display = ('nombre', 'apellido', 'ci', 'cargo', 'rol')
    list_filter = ('rol',)
    search_fields = ('nombre', 'apellido', 'ci')
