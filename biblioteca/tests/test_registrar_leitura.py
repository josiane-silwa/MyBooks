from django.test import TestCase
from ..models import Usuario, Livro, RegistroLeitura
from ..services import adicionar_livro_biblioteca, registrar_leitura
from ..exceptions import RegraNegocioError

class RegistrarLeituraTest(TestCase):
    
    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username="teste_leitura",
            email="leitura@mybooks.com",
            password="Teste@123456",
        )
        
        self.livro = Livro.objects.create(
            titulo="Clean Code",
            numero_paginas=400,
        )
        
        self.entrada = adicionar_livro_biblioteca(
            usuario=self.usuario,
            livro_id=self.livro.id,
        )
        
    def test_registrar_leitura_com_sucesso(self):
        registro = registrar_leitura(
            entrada=self.entrada,
            pagina=50,
            anotacao="Primeira sessão de leitura.",
        )
        
        self.assertIsNotNone(registro.id)
        self.assertEqual(registro.pagina, 50)
        self.assertEqual(
            registro.anotacao,
            "Primeira sessão de leitura.",
        )
        
        self.entrada.refresh_from_db()
        
        self.assertEqual(self.entrada.pagina_atual, 50)
        
    def test_impedir_registro_de_pagina_negativa(self):
        with self.assertRaises(RegraNegocioError):
            registrar_leitura(
                entrada=self.entrada,
                pagina=-1,
                anotacao="Página inválida.",
            )
            
        self.assertEqual(
            RegistroLeitura.objects.filter(
                biblioteca_usuario=self.entrada
            ).count(),
            0,
        )
        
    def test_impedir_pagina_superior_ao_total(self):
        with self.assertRaises(RegraNegocioError):
            registrar_leitura(
                entrada=self.entrada,
                pagina=450,
                anotacao="Página inválida."
            )
            
        self.assertEqual(
            RegistroLeitura.objects.filter(
                biblioteca_usuario=self.entrada
            ).count(),
            0,
        )
        
    def test_impedir_retrocesso_no_progresso(self):
        registrar_leitura(
            entrada=self.entrada,
            pagina=100,
            anotacao="Primeira leitura.",
        )
        
        with self.assertRaises(RegraNegocioError):
            registrar_leitura(
                entrada=self.entrada,
                pagina=80,
                anotacao="Tentativa de retrocesso."
            )
            
        self.entrada.refresh_from_db()
        
        self.assertEqual(self.entrada.pagina_atual, 100)
        
        self.assertEqual(
            RegistroLeitura.objects.filter(
                biblioteca_usuario=self.entrada
            ).count(),
            1,
        )
        
    def test_registro_e_progresso_sao_atualizados_juntos(self):
        registro = registrar_leitura(
            entrada=self.entrada,
            pagina=120,
            anotacao="Leitura concluída hoje.",
        )
        
        self.entrada.refresh_from_db()
        
        self.assertEqual(registro.pagina, 120)
        self.assertEqual(self.entrada.pagina_atual, 120)
        self.assertEqual(self.entrada.status, "lendo")