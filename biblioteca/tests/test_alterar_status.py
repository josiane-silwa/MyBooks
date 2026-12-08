from django.test import TestCase
from django.utils import timezone
from ..models import Usuario, Livro, BibliotecaUsuario
from ..services import adicionar_livro_biblioteca, alterar_status_leitura
from ..exceptions import RegraNegocioError

class AlterarStatusLeituraTest(TestCase):
    
    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username="teste_status",
            email="status@mybooks.com",
            password="Teste@123456",
        )
        
        self.livro = Livro.objects.create(
            titulo="Arquitetura Limpa",
            numero_paginas=350,
        )
        
        self.entrada = adicionar_livro_biblioteca(
            usuario=self.usuario,
            livro_id=self.livro.id,
        )
        
    def test_alterar_status_para_lendo(self):
        entrada = alterar_status_leitura(
            entrada=self.entrada,
            novo_status=BibliotecaUsuario.StatusLeitura.LENDO,
        )
        
        self.assertEqual(
            entrada.status,
            BibliotecaUsuario.StatusLeitura.LENDO,
        )
        
        self.assertIsNotNone(entrada.data_inicio)
        
    def test_alterar_status_para_lido(self):
        entrada = alterar_status_leitura(
            entrada=self.entrada,
            novo_status=BibliotecaUsuario.StatusLeitura.LIDO,
        )
        
        
        self.assertEqual(
            entrada.status,
            BibliotecaUsuario.StatusLeitura.LIDO,
        )
        
        
        self.assertIsNotNone(entrada.data_inicio)
        self.assertEqual(
            entrada.data_conclusao,
            timezone.localdate(),
        )
        
    def test_reabrir_livro_concluido(self):
        alterar_status_leitura(
            entrada=self.entrada,
            novo_status=BibliotecaUsuario.StatusLeitura.LIDO,
        )
        
        entrada = alterar_status_leitura(
            entrada=self.entrada,
            novo_status=BibliotecaUsuario.StatusLeitura.LENDO,
        )
        
        self.assertEqual(
            entrada.status,
            BibliotecaUsuario.StatusLeitura.LENDO,
        )
        
        self.assertIsNone(entrada.data_conclusao)
        self.assertIsNotNone(entrada.data_inicio)
        
    def test_alterar_status_para_abandonado(self):
        alterar_status_leitura(
            entrada=self.entrada,
            novo_status=BibliotecaUsuario.StatusLeitura.LENDO,
        )
        
        entrada =alterar_status_leitura(
            entrada=self.entrada,
            novo_status=BibliotecaUsuario.StatusLeitura.ABANDONADO,
        )
        
        self.assertEqual(
            entrada.status,
            BibliotecaUsuario.StatusLeitura.ABANDONADO,
        )
        
        self.assertIsNotNone(entrada.data_inicio)
        self.assertIsNone(entrada.data_conclusao)
        
    def test_alterar_status_para_quero_ler(self):
        alterar_status_leitura(
            entrada=self.entrada,
            novo_status=BibliotecaUsuario.StatusLeitura.LIDO,
        )
        
        entrada = alterar_status_leitura(
            entrada=self.entrada,
            novo_status=BibliotecaUsuario.StatusLeitura.QUERO_LER,
        )
        
        self.assertEqual(
            entrada.status,
            BibliotecaUsuario.StatusLeitura.QUERO_LER,
        )
        
        self.assertIsNone(entrada.data_conclusao)
        
    def test_impedir_status_invalido(self):
        with self.assertRaises(RegraNegocioError):
            alterar_status_leitura(
                entrada=self.entrada,
                novo_status="status_inexistente",
            )
            
        self.entrada.refresh_from_db()
        
        self.assertEqual(
            self.entrada.status,
            BibliotecaUsuario.StatusLeitura.QUERO_LER,
        )