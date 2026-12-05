from django.db import models
from .editora import Editora
from .autor import Autor
from .categoria import Categoria

class Livro(models.Model):
    titulo = models.CharField(
        max_length=255,
        verbose_name="Título",
    )
    
    isbn = models.CharField(
        max_length=20,
        unique=True,
        null=True,
        blank=True,
        verbose_name="ISBN",
    )
    
    descricao = models.TextField(
        blank=True,
        verbose_name="Descrição",
    )
    
    data_publicacao = models.DateField(
        null=True,
        blank=True,
        verbose_name="Data da publicação",
    )
    
    numero_paginas = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="Número de páginas",
    )
    
    capa_url = models.URLField(
        blank=True,
        verbose_name="URL da capa",
    )
    
    editora = models.ForeignKey(
        Editora,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="livros",
        verbose_name="Editora",
    )
    
    autores = models.ManyToManyField(
        Autor,
        through="LivroAutor",
        related_name="livros",
        verbose_name="Autores",
    )
    
    categorias = models.ManyToManyField(
        Categoria,
        related_name="livros",
        blank=True,
        verbose_name="Categorias",
    )
    
    criado_em = models.DateTimeField(
        auto_now_add=True,
    )
    
    atualizado_em = models.DateTimeField(
        auto_now=True,
    )
    
    class Meta:
        db_table = "livros"
        ordering = ["titulo"]
        indexes = [
            models.Index(fields=["titulo"]),
        ]
        verbose_name = "Livro"
        verbose_name_plural = "Livros"
        
    def __str__(self):
        return self.titulo