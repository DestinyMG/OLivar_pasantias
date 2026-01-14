from rest_framework import serializers
from .models import ReporteTecnico
from login.models import UserLogin

class ReporteTecnicoSerializer(serializers.ModelSerializer):
    usuario_id = serializers.PrimaryKeyRelatedField(
        queryset=UserLogin.objects.all(),
        source='usuario',
        write_only=True
    )

    usuario = serializers.StringRelatedField(read_only=True)

    class Meta:
        model = ReporteTecnico
        fields = [
            'id',
            'codigo',
            'nombre',
            'tipo',
            'estado',
            'descripcion',
            'fecha_creacion',
            'usuario',
            'usuario_id',
        ]
