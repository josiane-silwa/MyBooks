from django.db import models
from .autor import Autor
from .livro import Livro

class LivroAutor(models.Model):
    livro = models.ForeignKey(
        Livro,
        on_delete=models.CASCADE,
        related_name="livro_autores",
    )

    autor = models.ForeignKey(
        Autor,
        on_delete=models.CASCADE,
        related_name="autor_livros",
    )
    
    class Meta:
        db_table = "livro_autores"
        constraints = [
            models.UniqueConstraint(
                fields=["livro", "autor"],
                name="unique_livro_autor",
            ),
        ]
        verbose_name = "Autor do livro"
        verbose_name_plural = "Autores dos livros"
        
    def __str__(self):
        return f"{self.livro} - {self.autor}"