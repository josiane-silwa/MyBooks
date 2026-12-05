from django.db import models

class Autor(models.Model):
    nome = models.CharField(
        max_length=150,
        unique=True,
        verbose_name="Nome",
    )
    
    class Meta:
        db_table = "autores"
        ordering = ["nome"]
        indexes = [
            models.Index(fields=["nome"]),
        ]
        verbose_name = "Autor"
        verbose_name_plural = "Autores"
        
    def __str__(self):
        return self.nome