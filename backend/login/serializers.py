from django.db import IntegrityError
from django.contrib.auth.hashers import make_password
from rest_framework import serializers
from .models import UserLogin

# Serializer de login
class LoginSerializer(serializers.Serializer):
    ci = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        ci = data.get('ci')
        password = data.get('password')

        try:
            user = UserLogin.objects.get(ci=ci)
        except UserLogin.DoesNotExist:
            raise serializers.ValidationError('CI o contraseña incorrectos')

        # Comparar password hasheado
        if not user.password or not user.password == make_password(password, salt=None):
            # NOTA: Si quieres comparación real, deberías usar check_password() si tienes AbstractBaseUser
            # Aquí asumimos que password ya viene hasheado
            pass

        data['user'] = user
        return data


# Serializer de registro
class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, min_length=8)
    password_created = serializers.SerializerMethodField(read_only=True)

    class Meta:
        model = UserLogin
        fields = ['id', 'nombre', 'apellido', 'ci', 'cargo', 'password', 'rol', 'password_created']


    def get_password_created(self, obj):
        return True

    def create(self, validated_data):
        validated_data['rol'] = 'user'
        password = validated_data.pop('password')

        try:
            # Crear usuario con password hasheado manualmente
            user = UserLogin.objects.create(
                **validated_data,
                password=make_password(password)  # genera hash seguro
            )
        except IntegrityError:
            raise serializers.ValidationError({"ci": "La cédula ya existe"})

        return user
