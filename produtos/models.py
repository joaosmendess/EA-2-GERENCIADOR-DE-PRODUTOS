"""
Passo 1: Modelo de Produto
Contém os atributos: nome, descrição, preço e validade
"""
from django.db import models


class Produto(models.Model):
    """
    Modelo que representa um Produto no sistema.
    
    Atributos:
        nome: Nome do produto
        descrição: Descrição detalhada do produto
        preço: Preço do produto em reais
        validade: Data de validade do produto
    """
    nome = models.CharField(
        max_length=200,
        verbose_name='Nome',
        help_text='Nome do produto'
    )
    
    descricao = models.TextField(
        verbose_name='Descrição',
        help_text='Descrição detalhada do produto'
    )
    
    preco = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        verbose_name='Preço',
        help_text='Preço do produto em R$'
    )
    
    validade = models.DateField(
        verbose_name='Validade',
        help_text='Data de validade do produto'
    )
    
    # Campos automáticos para controle
    criado_em = models.DateTimeField(auto_now_add=True)
    atualizado_em = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = 'Produto'
        verbose_name_plural = 'Produtos'
        ordering = ['-criado_em']
    
    def __str__(self):
        return self.nome

