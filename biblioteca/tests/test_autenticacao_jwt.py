from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

Usuario = get_user_model()

class AutenticacaoJWTAPITestCase(APITestCase):
    
    url = "/api/token/"
    
    def setUp(self):
        self.senha = "SenhaForte@123456"
        
        self.usuario = Usuario.objects.create_user(
            username="usuario_teste",
            email="teste@mybooks.com",
            password=self.senha,
        )
        
    def test_autenticar_com_email_e_senha_validos(self):
        dados = {
            "email": self.usuario.email,
            "password": self.senha,
        }
        
        resposta = self.client.post(
            self.url,
            dados,
            format="json",
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_200_OK,
        )
        
        self.assertIn("access", resposta.data)
        self.assertIn("refresh", resposta.data)
        
        self.assertTrue(resposta.data["access"])
        self.assertTrue(resposta.data["refresh"])
        
    def test_autenticar_com_senha_incorreta(self):
        dados = {
            "email": self.usuario.email,
            "password": "SenhaErrada@123456",
        }
        
        resposta = self.client.post(
            self.url,
            dados,
            format="json",
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_401_UNAUTHORIZED,
        )
        
        self.assertNotIn("access", resposta.data)
        self.assertNotIn("refresh", resposta.data)
        
    def test_renovar_access_token(self):
        #Primeiro, autentica o usuario.
        resposta_login = self.client.post(
            self.url,
            {
                "email": self.usuario.email,
                "password": self.senha,
            },
            format="json",
        )
        
        refresh_token = resposta_login.data["refresh"]
        
        # Solicita a renovacao do access token.
        resposta_refresh = self.client.post(
            "/api/token/refresh/",
            {
                "refresh": refresh_token,
            },
            format="json",
        )
        
        self.assertEqual(
            resposta_refresh.status_code,
            status.HTTP_200_OK,
        )
        
        self.assertIn("access", resposta_refresh.data)
        self.assertTrue(resposta_refresh.data["access"])
        
        self.assertIn("refresh", resposta_refresh.data)
        self.assertTrue(resposta_refresh.data["refresh"])
        
        