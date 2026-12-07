from django.db import transaction
from django.utils import timezone

from ..models import Livro, BibliotecaUsuario
from ..exceptions import RegraNegocioError

@transaction.atomic
def alterar_status_leitura(*, entrada, novo_status):
    """
    Altera o status de leitura e mantém as datas coerentes.
    """
    
    status_validos = BibliotecaUsuario.StatusLeitura.values
    
    if novo_status not in status_validos:
        raise RegraNegocioError("Status de leitura inválido.")
    
    hoje = timezone.localdate()
    
    if novo_status == BibliotecaUsuario.StatusLeitura.LENDO:
        if entrada.data_inicio is None:
            entrada.data_inicio = hoje
            
        entrada.data_conclusao = None
        
    elif novo_status == BibliotecaUsuario.StatusLeitura.LIDO:
        entrada.data_conclusao = hoje
        
        if entrada.data_inicio is None:
            entrada.data_inicio = hoje
            
    elif novo_status in [
        BibliotecaUsuario.StatusLeitura.QUERO_LER,
        BibliotecaUsuario.StatusLeitura.ABANDONADO,
    ]:
        entrada.data_conclusao = None
    
    entrada.status = novo_status
    
    entrada.save(
        update_fields=[
            "status",
            "data_inicio",
            "data_conclusao",
            "atualizado_em",
        ]
    )
    
    return entrada