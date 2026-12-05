from rest_framework import serializers
from ..models import RegistroLeitura, BibliotecaUsuario

class RegistroLeituraSerializer(serializers.ModelSerializer):
    
    biblioteca_usuario = serializers.PrimaryKeyRelatedField(
        queryset=BibliotecaUsuario.objects.all()
    )
    
    class Meta:
        model = RegistroLeitura
        fields = [
            "id", 
            "biblioteca_usuario",
            "pagina",
            "anotacao",
            "criado_em",
        ]
        
        read_only_fields = [
            "id",
            "criado_em",
        ]
        
    def validate_pagina(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "A página não pode ser negativa."
            )
            
        return value