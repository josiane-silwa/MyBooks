from django.contrib.auth import authenticate, get_user_model
from rest_framework import serializers
from rest_framework.exceptions import AuthenticationFailed
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

Usuario = get_user_model()

class EmailTokenObtainPairSerializer(TokenObtainPairSerializer):
    
    email = serializers.EmailField()
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        
        # O Simple JWT adiciona username dinamicamente.
        # Removemos esse campo para aceitar somente e-mail.
        self.fields.pop(self.username_field, None)
    
    def validate(self, attrs):
        email = attrs.get("email")
        password = attrs.get("password")
        
        try:
            usuario = Usuario.objects.get(email__iexact=email)
        except Usuario.DoesNotExist:
            raise AuthenticationFailed(
                "E-mail ou senha inválidos."
            )
            
        usuario_autenticado = authenticate(
            request=self.context.get("request"),
            username=usuario.get_username(),
            password=password,
        )
        
        if usuario_autenticado is None:
            raise AuthenticationFailed(
                "E-mail ou senha inválidos."
            )
            
        refresh = self.get_token(usuario_autenticado)
        
        return {
            "refresh": str(refresh),
            "access": str(refresh.access_token),
        }