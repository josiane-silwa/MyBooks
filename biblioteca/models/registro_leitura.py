from django.db import models
from .biblioteca_usuario import BibliotecaUsuario

class RegistroLeitura(models.Model):
    
    biblioteca_usuario = models.ForeignKey(
        BibliotecaUsuario,
        on_delete=models.CASCADE,
        related_name="registros_leitura",
        verbose_name="Livro da biblioteca",
    )
    
    pagina = models.PositiveIntegerField(
        verbose_name="Página",
    )
    
    anotacao = models.TextField(
        blank=True,
        verbose_name="Anotação",
    )
    
    criado_em = models.DateTimeField(
        auto_now_add=True,
    )
    
    class Meta:
        db_table = "registros_leitura"
        ordering = ["-criado_em"]
        
        indexes = [
            models.Index(
                fields=["biblioteca_usuario", "-criado_em"],
            ),
        ]
        
        verbose_name = "Registro de leitura"
        verbose_name_plural = "Registros de leitura"
        
    def __str__(self):
        return f"{self.biblioteca_usuario}" f"- Página {self.pagina}"
    