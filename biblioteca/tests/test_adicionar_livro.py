from django.test import TestCase

from ..models import Usuario, Livro, BibliotecaUsuario
from ..services import adicionar_livro_biblioteca
from ..exceptions import RegraNegocioError

class AdicionarLivroBibliotecaTest(TestCase):
    
    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username="teste",
            email="teste@mybooks.com",
            password="Teste@123456",
        )
        
        self.livro = Livro.objects.create(
            titulo="Aprendendo Django",
            numero_paginas=250,
        )
        
    def test_adicionar_livro_com_sucesso(self):
        entrada = adicionar_livro_biblioteca(
            usuario=self.usuario,
            livro_id=self.livro.id,
        )
        
        self.assertIsNotNone(entrada.id)
        self.assertEqual(entrada.usuario, self.usuario)
        self.assertEqual(entrada.livro, self.livro)
        self.assertEqual(
            entrada.status, 
            BibliotecaUsuario.StatusLeitura.QUERO_LER,
        )
        
    def test_impedir_adicionar_livro_duplicado(self):
        adicionar_livro_biblioteca(
            usuario=self.usuario,
            livro_id=self.livro.id,
        )
        
        with self.assertRaises(RegraNegocioError):
            adicionar_livro_biblioteca(
                usuario=self.usuario,
                livro_id=self.livro.id,
            )
            
        self.assertEqual(
            BibliotecaUsuario.objects.filter(
                usuario=self.usuario,
                livro=self.livro,
            ).count(),
            1,
        )