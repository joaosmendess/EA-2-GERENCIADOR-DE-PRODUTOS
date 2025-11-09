"""
Passo 3: Formulário ProdutoForm
Formulário para cadastro de produtos com os respectivos dados do modelo
"""
from django import forms
from .models import Produto


class ProdutoForm(forms.ModelForm):
    """
    Formulário para criar e editar produtos.
    Baseado no modelo Produto com campos: nome, descrição, preço e validade.
    """
    
    class Meta:
        model = Produto
        fields = ['nome', 'descricao', 'preco', 'validade']
        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Digite o nome do produto'
            }),
            'descricao': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Digite a descrição do produto',
                'rows': 4
            }),
            'preco': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': '0.00',
                'step': '0.01'
            }),
            'validade': forms.DateInput(attrs={
                'class': 'form-control',
                'type': 'date'
            }),
        }
        labels = {
            'nome': 'Nome do Produto',
            'descricao': 'Descrição',
            'preco': 'Preço (R$)',
            'validade': 'Data de Validade'
        }

