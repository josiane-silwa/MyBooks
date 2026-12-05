from django.db import models

class Editora(models.Model):
    nome = models.CharField(
        max_length=150,
        unique=True,
        verbose_name="Nome",
    )
    
    class Meta:
        db_table = "editoras"
        ordering = ["nome"]
        verbose_name = "Editora"
        verbose_name_plural = "Editoras"
        
    def __str__(self):
        return self.nome