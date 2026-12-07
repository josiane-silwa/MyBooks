from django.db import models
from .livro import Livro

class BibliotecaUsuario(models.Model):
    
    class StatusLeitura(models.TextChoices):
        QUERO_LER = "quero_ler", "Quero ler"
        LENDO = "lendo", "Lendo"
        LIDO = "lido", "Lido"
        ABANDONADO = "abandonado", "Abandonado"
        
    usuario = models.ForeignKey(
        "biblioteca.usuario",
        on_delete=models.CASCADE,
        related_name="biblioteca",
        verbose_name="Usuário",
    )
    
    livro = models.ForeignKey(
        Livro,
        on_delete=models.CASCADE,
        related_name="bibliotecas",
        verbose_name="Livro",
    )
    
    status = models.CharField(
        max_length=20,
        choices=StatusLeitura.choices,
        default=StatusLeitura.QUERO_LER,
        verbose_name="Status de leitura",
    )
    
    pagina_atual = models.PositiveIntegerField(
        default=0,
        verbose_name="Página atual",
    )
    
    favorito = models.BooleanField(
        default=False,
        verbose_name="Favorito",
    )
    
    data_inicio = models.DateField(
        null=True,
        blank=True,
        verbose_name="Data de início",
    )
    
    data_conclusao = models.DateField(
        null=True,
        blank=True,
        verbose_name="Data de cnoclusão",
    )
    
    adicionado_em = models.DateTimeField(
        auto_now_add=True,
    )
    
    atualizado_em = models.DateTimeField(
        auto_now=True,
    )
    
    class Meta:
        db_table = "biblioteca_usuarios"
        ordering = ["-adicionado_em"]
        
        constraints = [
            models.UniqueConstraint(
                fields=["usuario", "livro"],
                name="unique_usuario_livro",
            ),
        ]
        
        """
            # substituindo nome dos indexes
            # name="idx_biblioteca_usuario_status",
            # name="idx_usuario_status",
            # name="idx_biblioteca_usuario_favorito",
            # name="idx_usuario_favorito",
        """
        indexes = [
            models.Index(
                fields=["usuario", "status"],
                name="idx_usuario_status",
            ),
            
            models.Index(
                fields=["usuario", "favorito"],
                name="idx_usuario_favorito",
            ), 
        ]
        
        verbose_name = "Livro da Biblioteca"
        verbose_name_plural = "Livros das Bibliotecas"
        
    def __str__(self):
        return f"{self.usuario} - {self.livro}"
        