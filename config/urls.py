from django.contrib import admin
from django.urls import path, include # Importe o include aqui

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('livros.urls')), # Encaminha a página inicial para o app livros
]