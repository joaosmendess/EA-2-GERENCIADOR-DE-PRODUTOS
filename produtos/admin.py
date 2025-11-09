"""
Configuração do Django Admin para o modelo Produto
"""
from django.contrib import admin
from .models import Produto


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    """
    Administração do modelo Produto no Django Admin
    """
    list_display = ['nome', 'preco', 'validade', 'criado_em']
    list_filter = ['validade', 'criado_em']
    search_fields = ['nome', 'descricao']
    date_hierarchy = 'criado_em'
    ordering = ['-criado_em']
    
    fieldsets = (
        ('Informações do Produto', {
            'fields': ('nome', 'descricao')
        }),
        ('Detalhes Comerciais', {
            'fields': ('preco', 'validade')
        }),
        ('Informações de Sistema', {
            'fields': ('criado_em', 'atualizado_em'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['criado_em', 'atualizado_em']

