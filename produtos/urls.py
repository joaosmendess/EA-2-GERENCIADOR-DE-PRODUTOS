"""
URLs da aplicação produtos
"""
from django.urls import path
from . import views

urlpatterns = [
    path('', views.produto_new, name='produto_new'),
    path('lista/', views.produto_lista, name='produto_lista'),
]

