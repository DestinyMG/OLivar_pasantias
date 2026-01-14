from django.db import models
from django.contrib.auth.hashers import make_password, check_password

class UserLogin(models.Model):

    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('user', 'User'),
    )

    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    ci = models.CharField(max_length=20, unique=True)
    cargo = models.CharField(max_length=100)
    password = models.CharField(max_length=128)
    rol = models.CharField(
        max_length=10,
        choices=ROLE_CHOICES,
        default='user'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        # Encriptar password solo si no está encriptada
        if not self.password.startswith('pbkdf2_'):
            self.password = make_password(self.password)
        super().save(*args, **kwargs)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password)

    def __str__(self):
        return f"{self.nombre} {self.apellido} - {self.rol}"
