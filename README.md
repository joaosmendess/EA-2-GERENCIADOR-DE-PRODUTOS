# Sistema de Gerenciamento de Produtos - EA2

Sistema desenvolvido com Django Framework para gerenciamento de produtos, atendendo aos requisitos da 2ª Atividade Avaliativa.

## 📋 Requisitos Atendidos

### Passo 1 ✅
**Modelo Produto** em `produtos/models.py` com os atributos:
- Nome (CharField)
- Descrição (TextField)
- Preço (DecimalField)
- Validade (DateField)

### Passo 2 ✅
**Template base.html** em `templates/base.html` contendo:
- Bloco `content` para herança de templates
- Interface moderna com Bootstrap
- Menu de navegação responsivo

### Passo 3 ✅
**Formulário ProdutoForm** em `produtos/forms.py`:
- Baseado no modelo Produto
- Campos estilizados com Bootstrap
- Validações automáticas do Django

### Passo 4 ✅
**View produto_new** em `produtos/views.py`:
- Carrega o formulário
- Processa dados POST
- Insere informações no banco de dados
- Exibe mensagens de sucesso/erro

## 🚀 Como Executar

### 1. Instalar Dependências

```bash
pip install -r requirements.txt
```

### 2. Aplicar Migrações

```bash
python manage.py makemigrations
python manage.py migrate
```

### 3. Criar Superusuário (Opcional - para acessar o Admin)

```bash
python manage.py createsuperuser
```

### 4. Executar o Servidor

```bash
python manage.py runserver
```

### 5. Acessar o Sistema

- **Cadastro de Produtos**: http://localhost:8000/
- **Lista de Produtos**: http://localhost:8000/lista/
- **Django Admin**: http://localhost:8000/admin/

## 📁 Estrutura do Projeto

```
EA-2/
│
├── config/                 # Configurações do projeto
│   ├── __init__.py
│   ├── settings.py        # Configurações gerais
│   ├── urls.py            # URLs principais
│   ├── wsgi.py
│   └── asgi.py
│
├── produtos/              # Aplicação de produtos
│   ├── __init__.py
│   ├── models.py          # ✅ Passo 1: Modelo Produto
│   ├── forms.py           # ✅ Passo 3: ProdutoForm
│   ├── views.py           # ✅ Passo 4: produto_new()
│   ├── admin.py           # Configuração do Admin
│   ├── apps.py
│   └── urls.py
│
├── templates/             # Templates HTML
│   ├── base.html          # ✅ Passo 2: Template base com bloco content
│   └── produtos/
│       ├── produto_form.html    # Formulário de cadastro
│       └── produto_lista.html   # Lista de produtos
│
├── manage.py              # Gerenciador do Django
├── requirements.txt       # Dependências do projeto
└── README.md             # Este arquivo
```

## 🎯 Funcionalidades

### Cadastro de Produtos
- Formulário intuitivo com validações
- Campos: Nome, Descrição, Preço e Validade
- Mensagens de feedback ao usuário
- Interface responsiva e moderna

### Listagem de Produtos
- Visualização de todos os produtos cadastrados
- Tabela organizada com informações detalhadas
- Contador de total de produtos

### Django Admin
- Painel administrativo completo
- Filtros por data e validade
- Busca por nome e descrição
- Ordenação personalizável

## 🛠️ Tecnologias Utilizadas

- **Django 4.2+**: Framework web Python
- **SQLite**: Banco de dados (padrão)
- **Bootstrap 5**: Framework CSS
- **Bootstrap Icons**: Ícones

## 📚 Unidades de Aprendizagem Aplicadas

- **UA1**: Sistema de controle de versões (Git)
- **UA2**: Framework Django
- **UA3**: Django Admin configurado
- **UA4**: Arquitetura MVT (Model-View-Template)
- **UA5**: Forms e Templates
- **UA6**: Models e ORM
- **UA7**: Views e requisições HTTP
- **UA8**: Persistência de dados

## 👨‍💻 Desenvolvimento

Este projeto foi desenvolvido seguindo as melhores práticas do Django:
- Separação de responsabilidades (MVT)
- Código documentado
- Interface moderna e responsiva
- Validações de formulário
- Mensagens de feedback ao usuário

## 📝 Observações

- O banco de dados SQLite será criado automaticamente ao executar as migrações
- A SECRET_KEY está configurada para desenvolvimento (alterar em produção)
- DEBUG está ativado (desativar em produção)
- Configurações regionais: pt-br, timezone America/Sao_Paulo

