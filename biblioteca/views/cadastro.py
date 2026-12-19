from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from ..serializers.cadastro import CadastroUsuarioSerializer

class CadastroUsuarioView(CreateAPIView):
    
    serializer_class = CadastroUsuarioSerializer
    permission_classes = [AllowAny]