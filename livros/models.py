from django.db import models

from django.db import models

class Autor(models.Model):
    nome = models.CharField(max_length=100)
    biografia = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.nome

class Livro(models.Model):
    titulo = models.CharField(max_length=200)
    autor = models.ForeignKey(Autor, on_delete=models.CASCADE, related_name='livros')
    resumo = models.TextField(blank=True, null=True)
    data_publicacao = models.DateField()
    isbn = models.CharField(max_length=13, unique=True)
    disponivel = models.BooleanField(default=True)

    def __str__(self):
        return self.titulo