from rest_framework import serializers
from ..models import Avaliacao, Livro

class AvaliacaoSerializer(serializers.ModelSerializer):
    
    livro = serializers.PrimaryKeyRelatedField(
        queryset=Livro.objects.all()
    )
    
    nota = serializers.IntegerField(
        min_value=1,
        max_value=5,
    )
    
    class Meta:
        model = Avaliacao
        fields = [
            "id", 
            "livro",
            "nota",
            "comentario",
            "criado_em",
            "atualizado_em",
        ]
        
        read_only_fields = [
            "id",
            "criado_em",
            "atualizado",
        ]