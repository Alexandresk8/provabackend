from rest_framework.test import APITestCase
from rest_framework import status
from .models import Tarefa

class TarefaTests(APITestCase):

    def test_criar_tarefa(self):
        """Teste para verificar a criação de uma tarefa via API"""
        url = '/api/tarefas/'
        data = {'titulo': 'Estudar para a P2', 'descricao': 'Revisar Django e Docker'}
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Tarefa.objects.count(), 1)
        self.assertEqual(Tarefa.objects.get().titulo, 'Estudar para a P2')

    def test_listar_tarefas(self):
        """Teste para verificar a listagem de tarefas"""
        Tarefa.objects.create(titulo='Tarefa de Teste', descricao='Testando API')
        url = '/api/tarefas/'
        response = self.client.get(url, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)