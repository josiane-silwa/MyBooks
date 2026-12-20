from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from ..models import Livro
from ..serializers.livro import LivroSerializer

class LivroViewSet(ModelViewSet):
    
    queryset = (
        Livro.objects
        .select_related("editora")
        .prefetch_related("autores", "categorias")
    )
    
    serializer_class = LivroSerializer
    
    permission_classes = [
        IsAuthenticatedOrReadOnly
    ]
    