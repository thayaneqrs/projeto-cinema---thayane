from django.shortcuts import render

# Create your views here.

def home_view(request):
    return render(request, 'filmes/home.html')

def lista_view(request):
    return render(request, 'filmes/lista.html')

def detalhe_view(request):
    return render(request, 'filmes/detalhe.html')