from django.contrib.auth import get_user_model, password_validation
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

Usuario = get_user_model()

class CadastroUsuarioSerializer(serializers.ModelSerializer):
    
    password = serializers.CharField(
        write_only=True,
        required=True,
        trim_whitespace=False,
    )
    
    password_confirm = serializers.CharField(
        write_only=True,
        required=True,
        trim_whitespace=False,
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
            "password_confirm",
        ]
        
        read_only_fields = ["id"]
        
    def validate_email(self, value):
        if Usuario.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "Esse email já está cadastrado."
            )
            
        return value
    
    def validate(self, attrs):
        password = attrs.get("password")
        self.password_confirm = attrs.get("password_confirm")
        
        if password != self.password_confirm:
            raise serializers.ValidationError({
                "password_confirm": "As senhas não coincidem."
            })
            
        usuario = Usuario(
            username=attrs.get("username"),
            email=attrs.get("email"),
        )
        
        try:
            password_validation.validate_password(
                password,
                user=usuario,
            )
        except DjangoValidationError as erro:
            raise serializers.ValidationError({
                "password": list(erro.messages)
            })
            
        return attrs
    
    def create(self, validated_data):
        validated_data.pop("password_confirm")
        
        password = validated_data.pop("password")
        
        return Usuario.objects.create_user(
            password=password,
            **validated_data,
        )