from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

Usuario = get_user_model()

class CadastroUsuarioAPTITestCase(APITestCase):
    
    url = "/api/usuarios/cadastro/"
    
    def setUp(self):
        self.dados_usuario = {
            "username": "novo_usuario",
            "email": "novo@mybooks.com",
            "first_name": "Novo",
            "last_name": "Leitor",
            "password": "SenhaForte@123456",
            "password_confirm": "SenhaForte@123456",
        }
        
    def test_cadastrar_usuario_com_sucesso(self):
        resposta = self.client.post(
            self.url,
            self.dados_usuario,
            format="json",
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_201_CREATED,
        )
        
        self.assertEqual(Usuario.objects.count(), 1)
        
        usuario = Usuario.objects.get(
            username="novo_usuario"
        )
        
        self.assertEqual(
            usuario.email,
            "novo@mybooks.com",
        )
        
        self.assertTrue(
            usuario.check_password("SenhaForte@123456")
        )
        
        self.assertNotIn("password", resposta.data)
        self.assertNotIn("password_confirm", resposta.data)
        
        
    def test_cadastrar_usuario_com_email_duplicado(self):
        Usuario.objects.create_user(
            username="usuario_existente",
            email="novo@mybooks.com",
            password="SenhaForte@123456",
        )
        
        resposta = self.client.post(
            self.url,
            self.dados_usuario,
            format="json",
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST,
        )
        
        self.assertIn("email", resposta.data)
        
        self.assertEqual(Usuario.objects.count(), 1)
        
    def test_cadastrar_usuario_com_senhas_diferentes(self):
        dados = self.dados_usuario.copy()
        
        dados["password_confirm"] = "OutraSenha@123456"
        
        resposta = self.client.post(
            self.url,
            dados,
            format="json",
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST,
        )
        
        self.assertIn("password_confirm", resposta.data)
        
        self.assertEqual(Usuario.objects.count(), 0)
        
    def test_cadastrar_usuario_com_senha_fraca(self):
        dados = self.dados_usuario.copy()
        
        dados["password"] = "123"
        dados["password_confirm"] = "123"
        
        resposta = self.client.post(
            self.url,
            dados,
            format="json",
        )
        
        self.assertEqual(
            resposta.status_code,
            status.HTTP_400_BAD_REQUEST,
        )
        
        self.assertIn("password", resposta.data)
        
        self.assertEqual(Usuario.objects.count(), 0)