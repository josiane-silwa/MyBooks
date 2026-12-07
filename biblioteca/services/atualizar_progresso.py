from django.db import transaction
from django.utils import timezone

from ..models import Livro, BibliotecaUsuario
from ..exceptions import RegraNegocioError

@transaction.atomic
def atualizar_progresso(*, entrada, pagina_atual):
    """
    Atualiza a página de leitura.
    """
    
    if pagina_atual < 0:
        raise RegraNegocioError(
            "A página atual não pode ser negativa."
        )
        
    total_paginas = entrada.livro.numero_paginas
    
    if total_paginas is not None and pagina_atual > total_paginas:
        raise RegraNegocioError(
            f"O livro possui apenas {total_paginas} páginas."
        )
        
    entrada.pagina_atual = pagina_atual
    
    if (
        entrada.status == BibliotecaUsuario.StatusLeitura.QUERO_LER 
        and pagina_atual > 0
    ):
        entrada.status = BibliotecaUsuario.StatusLeitura.LENDO 
    
    if (
        entrada.status == BibliotecaUsuario.StatusLeitura.LENDO
        and entrada.data_inicio is None
    ):
        entrada.data_inicio = timezone.localdate()
        
    
    if pagina_atual < 0:
        raise RegraNegocioError(
            "A página atual não pode ser negativa."
        )

    if (
        entrada.livro.numero_paginas
        and pagina_atual > entrada.livro.numero_paginas
    ):
        raise RegraNegocioError(
            f"O livro possui apenas {entrada.livro.numero_paginas} páginas."
        )
    
    entrada.save(
        update_fields=[
            "pagina_atual",
            "status",
            "data_inicio",
            "atualizado_em",
        ]
    )
    
    return entrada