from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

# Register your models here.
from .models import (
    Usuario,
    Editora,
    Autor,
    Categoria,
    Livro,
    LivroAutor,
    BibliotecaUsuario,
    Avaliacao,
    RegistroLeitura,
)


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = (
        "username",
        "email",
        "first_name",
        "last_name",
        "is_active",
        "is_staff",
    )
    search_fields = ("username", "email", "first_name", "last_name")
    ordering = ("username",)

    
@admin.register(Editora)
class EditoraAdmin(admin.ModelAdmin):
    list_display = ("id", "nome")
    search_fields = ("nome",)
    ordering = ("nome",)


@admin.register(Autor)
class AutorAdmin(admin.ModelAdmin):
    list_display = ("id", "nome")
    search_fields = ("nome",)
    ordering = ("nome",)


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ("id", "nome")
    search_fields = ("nome",)
    ordering = ("nome",)


class LivroAutorInline(admin.TabularInline):
    model = LivroAutor
    extra = 1


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "titulo",
        "isbn",
        "editora",
        "data_publicacao",
    )
    search_fields = ("titulo", "isbn")
    list_filter = ("editora",)
    ordering = ("titulo",)
    filter_horizontal = ("categorias",)
    inlines = (LivroAutorInline,)

class RegistroLeituraInline(admin.TabularInline):
    model = RegistroLeitura
    extra = 0


@admin.register(BibliotecaUsuario)
class BibliotecaUsuarioAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "usuario",
        "livro",
        "status",
        "pagina_atual",
        "favorito",
    )
    search_fields = (
        "usuario__username",
        "livro__titulo",
    )
    list_filter = ("status", "favorito")
    inlines = (RegistroLeituraInline,)

@admin.register(Avaliacao)
class AvaliacaoAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "usuario",
        "livro",
        "nota",
        "criado_em",
    )
    search_fields = (
        "usuario__username",
        "livro__titulo",
    )
    list_filter = ("nota",)

