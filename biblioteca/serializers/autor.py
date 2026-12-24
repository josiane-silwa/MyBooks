from rest_framework import serializers
from ..models import Autor

class AutorSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Autor
        fields = ["id", "nome"]
        
        read_only_fields = [
            "id",
        ]