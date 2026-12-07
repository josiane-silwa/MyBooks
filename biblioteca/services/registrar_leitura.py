from django.db import transaction
from django.utils import timezone

from ..models import Livro, BibliotecaUsuario, RegistroLeitura
from ..exceptions import RegraNegocioError
from .atualizar_progresso import atualizar_progresso

@transaction.atomic
def registrar_leitura(*, entrada, pagina, anotacao=""):
    """
    Registra uma sessão de leitura e atualiza o progresso.
    """
    
    if pagina < 0:
        raise RegraNegocioError(
            "A página não pode ser negativa."
        )
        
    #total_paginas = entrada.livro.numero_paginas
    if (
        entrada.livro.numero_paginas
        and pagina > entrada.livro.numero_paginas
    ):
        raise RegraNegocioError(
            f"O livro possui apenas {entrada.livro.numero_paginas} páginas."
    )
        
    #if total_paginas is not None and pagina > total_paginas:
    #    raise RegraNegocioError(
    #        f"O livro possui apenas {total_paginas} páginas."
    #    )
        
    if pagina < entrada.pagina_atual:
        raise RegraNegocioError(
            "A página registrada não pode ser inferior "
            "ao progresso atual."
        )
        
    registro = RegistroLeitura.objects.create(
        biblioteca_usuario=entrada,
        pagina=pagina,
        anotacao=anotacao,
    )
    
    atualizar_progresso(
        entrada=entrada,
        pagina_atual=pagina,
    )
    
    return registro