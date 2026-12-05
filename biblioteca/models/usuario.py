from django.contrib.auth.models import AbstractUser
from django.db import models

class Usuario(AbstractUser):
    """
    Modelo de usuario personalizado do MyBooks.
    Aproveita os campos e recursos de autenticação do Django
    """
    
    email = models.EmailField(
        unique=True,
        verbose_name="E-mail",
    )
    
    class Meta:
        db_table = "usuarios"
        ordering = ["username"]
        verbose_name = "Usuário"
        verbose_name_plural = "Usuários"
        
    def __str__(self):
        return self.username