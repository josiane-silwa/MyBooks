from django.contrib.auth import get_user_model
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from rest_framework_simplejwt.tokens import RefreshToken
from ..models import Livro

Usuario = get_user_model()

class LivroJWTAPITestCase(APITestCase):
    
    def setUp(self):
        self.usuario = Usuario.objects.create_user(
            username="usuario_jwt",
            email="jwt@mybooks.com",
            password="SenhaForte@123",
        )
        
        self.livro = Livro.objects.create(
            titulo="Aprendendo Django",
            numero_paginas=300,
        )
        
        self.lista_url = reverse("livro-list")
        
    def autenticar_com_jwt(self):
        refresh = RefreshToken.for_user(self.usuario)
        access = str(refresh.access_token)
        
        self.client.credentials(
            HTTP_AUTHORIZATION=f"Bearer {access}"
        )
        
    def test_criar_livro_com_jwt_valido(self):
        self.autenticar_com_jwt()
    
        dados = {
            "titulo": "Django REST Framework",
            "numero_paginas": 250,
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
                titulo="Django REST Framework"
            ).exists()
        )
        
    def test_criar_livro_com_jwt_invalido(self):
        self.client.credentials(
            HTTP_AUTHORIZATION="Bearer token_invalido"
        )
        
        dados = {
            "titulo": "Livro com Token Invalido",
            "numero_paginas": 100,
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
        
    
    # Testar PATCH com JWT válido
    def test_atualizar_livro_com_patch_jwt_valido(self):
        self.autenticar_com_jwt()
        
        dados = {
            "titulo": "Aprendendo Django - Atualizado"
        }
        
        resposta = self.client.patch(
            reverse(
                "livro-detail",
                kwargs={"pk": self.livro.pk},
            ),
            dados,
            format="json",
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK,
        )
        
        self.livro.refresh_from_db()
        
        self.assertEqual(
            self.livro.titulo,
            "Aprendendo Django - Atualizado",
        )
        
    # Testar PUT com JWT válido
    def test_atualizar_livro_com_put_jwt_valido(self):
        self.autenticar_com_jwt()
        
        dados = {
            "titulo": "Python e Django",
            "isbn": None,
            "descricao": "Livro para estudos de desenvolvlimento web.",
            "data_publicacao": None,
            "numero_paginas": 400,
            "capa_url": "",
            "editora": None,
            "autores": [],
            "categorias": [],
        }
        
        resposta = self.client.put(
            reverse(
                "livro-detail",
                kwargs={"pk": self.livro.pk},
            ),
            dados,
            format="json",
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK,
        )
        
        self.livro.refresh_from_db()
        
        self.assertEqual(self.livro.titulo, "Python e Django")
        self.assertEqual(self.livro.numero_paginas, 400)
        
    # Testar DELETE com JWT válido
    def test_excluir_livro_com_jwt_validos(self):
        self.autenticar_com_jwt()
        
        resposta = self.client.delete(
            reverse(
                "livro-detail",
                kwargs={"pk": self.livro.pk},
            )
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_204_NO_CONTENT,
        )
        
        self.assertFalse(
            Livro.objects.filter(
                pk=self.livro.pk
            ).exists()
        )
        
    # PATCH sem JWT
    def test_atualizar_livro_sem_jwt(self):
        dados = {
            "titulo": "Tentativa de atualizacao sem token"
        }
        
        resposta = self.client.patch(
            reverse(
                "livro-detail",
                kwargs={"pk": self.livro.pk},
            ),
            dados,
            format="json",
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )
        
    # DELETE sem JWT
    def test_excluir_livro_sem_jwt(self):
        resposta = self.client.delete(
            reverse(
                "livro-detail",
                kwargs={"pk": self.livro.pk},
            )
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )
        
        self.assertTrue(
            Livro.objects.filter(
                pk=self.livro.pk
            ).exists()
        )
        
    # POST sem JWT
    def test_criar_livro_sem_jwt(self):
        dados = {
            "titulo": "Livro sem autenticacao",
            "numero_paginas": 150,
        }
        
        resposta = self.client.post(
            self.lista_url,
            dados,
            format="json",
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_401_UNAUTHORIZED
        )
        
        self.assertFalse(
            Livro.objects.filter(
                titulo="Livro sem autenticacao"
            ).exists()
        )