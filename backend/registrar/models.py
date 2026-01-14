from django.db import models
from login.models import UserLogin  # <- importa tu modelo de login

class ReporteTecnico(models.Model):
    ESTADO_CHOICES = (
        ('fallando', 'Fallando'),
        ('reparado', 'Reparado'),
    )

    usuario = models.ForeignKey(
        UserLogin, 
        on_delete=models.CASCADE, 
        related_name='reportes',
        null=True,
        blank=True,
    )
    codigo = models.CharField(max_length=50, unique=True)
    nombre = models.CharField(max_length=200)
    tipo = models.CharField(max_length=100)
    estado = models.CharField(max_length=10, choices=ESTADO_CHOICES, default='fallando')
    descripcion = models.TextField()
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.codigo} - {self.nombre} ({self.estado})"
