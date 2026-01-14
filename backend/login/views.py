from rest_framework import viewsets, status
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework_simplejwt.tokens import RefreshToken

from .models import UserLogin
from .serializers import RegisterSerializer, LoginSerializer
from rest_framework.views import APIView



# LoginView sigue igual
class LoginView(APIView):
    permission_classes = [AllowAny]

    def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if serializer.is_valid():
            user = serializer.validated_data['user']

            refresh = RefreshToken.for_user(user)

            return Response({
                'access': str(refresh.access_token),
                'refresh': str(refresh),
                'user': {
                    'id': user.id,
                    'nombre': user.nombre,
                    'apellido': user.apellido,
                    'ci': user.ci,
                    'cargo': user.cargo,
                    'rol': user.rol
                }
            }, status=status.HTTP_200_OK)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# UserViewSet para CRUD completo
class UserViewSet(viewsets.ModelViewSet):
    queryset = UserLogin.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny] 

    # Solo permitir crear usuarios a cualquiera, el resto requiere autenticación
    # def get_permissions(self):
    #     if self.action == 'create':
    #         return [AllowAny()]
    #     return [IsAuthenticated()]

    

    # Personalizar la respuesta del create
    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)
        headers = self.get_success_headers(serializer.data)
        return Response(
            {'message': 'Usuario registrado correctamente', 'user': serializer.data},
            status=status.HTTP_201_CREATED,
            headers=headers
        )

    # Opcional: agregar endpoint para refresh de JWT si quieres
    @action(detail=True, methods=['post'], permission_classes=[IsAuthenticated])
    def refresh_token(self, request, pk=None):
        user = self.get_object()
        refresh = RefreshToken.for_user(user)
        return Response({
            'access': str(refresh.access_token),
            'refresh': str(refresh)
        })
