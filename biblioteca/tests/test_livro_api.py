from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from ..models import Livro

Usuario = get_user_model()

class LivroViewSetAPITestCase(APITestCase):
    
    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username="usuario_teste",
            email="teste@mybooks.com",
            password="SenhaForte@123",
        )
        
        self.livro = Livro.objects.create(
            titulo="Aprendendo Django",
            numero_paginas=300,
        )
        
        self.lista_url = reverse("livro-list")
        self.detalhe_url = reverse(
            "livro-detail",
            kwargs={"pk": self.livro.pk},
        )
        
    def autenticar(self):
        self.client.force_authenticate(user=self.usuario)
        
    def test_listar_livros_sem_autenticacao(self):
        resposta = self.client.get(self.lista_url)
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK,
        )
        
    def test_consultar_livro_sem_autenticacao(self):
        resposta = self.client.get(self.detalhe_url)
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK,
        )
        
    def test_criar_livro_sem_autenticacao(self):
        dados = {
            "titulo": "Python para Iniciantes",
            "numer_paginas": 200,
        }
        
        resposta = self.client.post(
            self.lista_url,
            dados,
            format="json",
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )
        
    def test_criar_livro_com_autenticacao(self):
        self.autenticar()
        
        dados = {
            "titulo": "Python para Iniciantes",
            "numero_paginas": 200,
        }
        
        resposta = self.client.post(
            self.lista_url,
            dados,
            format="json",
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_201_CREATED,
        )
        
        self.assertTrue(
            Livro.objects.filter(
                titulo="Python para Iniciantes"
            ).exists()
        )