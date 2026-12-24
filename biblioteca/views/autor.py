from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticatedOrReadOnly
from ..models import Autor
from ..serializers.autor import AutorSerializer

class AutorViewSet(ModelViewSet):
    
    queryset = Autor.objects.all()
    
    serializer_class = AutorSerializer
    
    permission_classes = [
        IsAuthenticatedOrReadOnly,
    ]
    
    