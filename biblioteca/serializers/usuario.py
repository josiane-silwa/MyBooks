from rest_framework import serializers
from ..models import Usuario

class UsuarioSerializer(serializers.ModelSerializer):
    
    password = serializers.CharField(
        write_only=True,
        min_length=8,
        style={"input_type": "password"},
        
    )
    class Meta:
        model = Usuario
        fields = [
            "id", 
            "username",
            "email",
            "first_name",
            "last_name",
            "password",
        ]
        read_only_fields = ["id"]
        
    def create(self, validated_data):
        password = validated_data.pop("password")
        
        usuario = Usuario.objects.create_user(
            password=password,
            **validated_data,
        )
        
        return usuario