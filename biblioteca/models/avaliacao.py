from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from .livro import Livro

class Avaliacao(models.Model):
    
    usuario = models.ForeignKey(
        "biblioteca.usuario",
        on_delete=models.CASCADE,
        related_name="avaliacoes",
        verbose_name="Usuário",
    )
    
    livro = models.ForeignKey(
        Livro,
        on_delete=models.CASCADE,
        related_name="avaliacoes",
        verbose_name="Livro",
    )
    
    nota = models.PositiveSmallIntegerField(
        validators=[
            MinValueValidator(1),
            MaxValueValidator(5),
        ],
        verbose_name="Nota",
    )
    
    comentario = models.TextField(
        blank=True,
        verbose_name="Comentário",
    )
    
    criado_em = models.DateTimeField(
        auto_now_add=True,
    )
    
    atualizado_em = models.DateTimeField(
        auto_now=True,
    )
    
    class Meta:
        db_table = "avaliacoes"
        
        constraints = [
            models.UniqueConstraint(
                fields=["usuario", "livro"],
                name="unique_avaliacao_usuario_livro",
            ),
            models.CheckConstraint(
                condition=(
                    models.Q(nota__gte=1)
                    & models.Q(nota__lte=5)
                ),
                name="nota_entre_um_e_cinco",
            ),
        ]
        
        indexes = [
            models.Index(
                fields=["livro"],
                name="idx_avaliacao_livro",
            ),
        ]
        
        verbose_name = "Avaliação"
        verbose_name_plural = "Avaliações"
        
    def __str__(self):
        return f"{self.usuario} - {self.livro} ({self.nota})"