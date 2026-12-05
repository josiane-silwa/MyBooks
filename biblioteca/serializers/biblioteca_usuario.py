from rest_framework import serializers
from ..models import BibliotecaUsuario, Livro

class BibliotecaUsuarioSerializer(serializers.ModelSerializer):
    
    livro = serializers.PrimaryKeyRelatedField(
        queryset=Livro.objects.all(),
    )
    
    status = serializers.ChoiceField(
        choices=BibliotecaUsuario.StatusLeitura.choices,
        required=False,
    )
    
    class Meta:
        model = BibliotecaUsuario
        fields = [
            "id", 
            "livro",
            "status",
            "pagina_atual",
            "favorito",
            "data_inicio",
            "data_conclusao",
            "adicionado_em",
            "atualizado_em",
        ]
        
        read_only_fields = [
            "id",
            "adicionado_em",
            "atualizado_em",
        ]
        