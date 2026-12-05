from rest_framework import serializers
from ..models import Livro, Editora, Autor, Categoria

class LivroSerializer(serializers.ModelSerializer):
    
    editora = serializers.PrimaryKeyRelatedField(
        queryset=Editora.objects.all(),
        required=False,
        allow_null=True,
    )
    
    autores = serializers.PrimaryKeyRelatedField(
        queryset=Autor.objects.all(),
        many=True,
        required=False,
    )
    
    categorias = serializers.PrimaryKeyRelatedField(
        queryset=Categoria.objects.all(),
        many=True,
        required=False,
    )
    
    class Meta:
        model = Livro
        fields = [
            "id", 
            "titulo",
            "isbn",
            "descricao",
            "data_publicacao",
            "numero_paginas",
            "capa_url",
            "editora",
            "autores",
            "categorias",
            "criado_em",
            "atualizado_em",
        ]
        read_only_fields = [
            "id",
            "criado_em",
            "atualizado_em",
        ]