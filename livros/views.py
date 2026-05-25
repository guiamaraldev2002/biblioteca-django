from django.shortcuts import render
from .models import Livro

def lista_livros(request):
    # Busca todos os livros cadastrados no banco de dados
    todos_livros = Livro.objects.all()
    # Envia os livros para o arquivo HTML renderizar
    return render(request, 'livros/lista_livros.html', {'livros': todos_livros})