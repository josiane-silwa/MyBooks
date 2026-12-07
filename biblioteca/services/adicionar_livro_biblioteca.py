from django.db import transaction
from django.utils import timezone

from ..models import Livro, BibliotecaUsuario, Usuario
from ..exceptions import RegraNegocioError

def adicionar_livro_biblioteca(*, usuario, livro_id):
    """
    Adiciona um livro à biblioteca pessoal do usuario.
    Impede que o mesmo livro seja adicionado duas vezes.
    """
    
    try:
        livro = Livro.objects.get(pk=livro_id)
    except Livro.DoesNotExist:
        raise RegraNegocioError("Livro não encontrado.")
    
    entrada, criado = BibliotecaUsuario.objects.get_or_create(
        usuario=usuario,
        livro=livro,
    )
    
    if not criado:
        raise RegraNegocioError(
            "Este livro já existe na sua biblioteca."
        )
    
    return entrada
    