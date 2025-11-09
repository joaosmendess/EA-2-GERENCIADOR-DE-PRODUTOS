"""
Passo 4: View produto_new
View para carregar o formulário e inserir produtos no banco de dados
"""
from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ProdutoForm
from .models import Produto


def produto_new(request):
    """
    View para cadastrar novos produtos.
    
    - GET: Carrega o formulário vazio
    - POST: Processa os dados e salva no banco de dados
    """
    if request.method == 'POST':
        # Carrega o formulário com os dados enviados
        form = ProdutoForm(request.POST)
        
        # Valida e salva os dados
        if form.is_valid():
            # Insere no banco de dados
            produto = form.save()
            messages.success(request, f'Produto "{produto.nome}" cadastrado com sucesso!')
            return redirect('produto_new')
        else:
            messages.error(request, 'Erro ao cadastrar produto. Verifique os campos.')
    else:
        # Carrega o formulário vazio
        form = ProdutoForm()
    
    # Lista todos os produtos cadastrados
    produtos = Produto.objects.all()
    
    context = {
        'form': form,
        'produtos': produtos
    }
    
    return render(request, 'produtos/produto_form.html', context)


def produto_lista(request):
    """
    View auxiliar para listar todos os produtos cadastrados
    """
    produtos = Produto.objects.all()
    context = {
        'produtos': produtos
    }
    return render(request, 'produtos/produto_lista.html', context)

