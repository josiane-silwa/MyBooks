from django.test import TestCase
from ..models import Usuario, Livro, BibliotecaUsuario
from ..services import adicionar_livro_biblioteca, atualizar_progresso
from ..exceptions import RegraNegocioError

class AtualizarProgressoTest(TestCase):
    
    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username="teste_progresso",
            email="progresso@mybooks.com",
            password="Teste@123456",
        )
        
        self.livro = Livro.objects.create(
            titulo="Python pa Desenvolvedores",
            numero_paginas=300
,        )
        
        self.entrada = adicionar_livro_biblioteca(
            usuario=self.usuario,
            livro_id=self.livro.id,
        )
        
    def test_atualizar_progresso_com_sucesso(self):
        entrada = atualizar_progresso(
            entrada=self.entrada,
            pagina_atual=50,
        )
        
        self.assertEqual(entrada.pagina_atual, 50)
        
        entrada.refresh_from_db()
        
        self.assertEqual(entrada.pagina_atual, 50)
        
    def test_alterar_status_automaticamente_para_lendo(self):
        entrada = atualizar_progresso(
            entrada=self.entrada,
            pagina_atual=50,
        )
        
        self.assertEqual(
            entrada.status,
            BibliotecaUsuario.StatusLeitura.LENDO,
        )
        
        self.assertIsNotNone(entrada.data_inicio)
        
    def test_impedir_pagina_negativa(self):
        with self.assertRaises(RegraNegocioError):
            atualizar_progresso(
                entrada=self.entrada,
                pagina_atual=-1,
            )
            
        self.entrada.refresh_from_db()
        
        self.assertEqual(self.entrada.pagina_atual, 0)
        
        
    def test_impedir_pagina_superior_ao_total(self):
        with self.assertRaises(RegraNegocioError):
            atualizar_progresso(
                entrada=self.entrada,
                pagina_atual=350,
            )

        self.entrada.refresh_from_db()

        self.assertEqual(self.entrada.pagina_atual, 0)