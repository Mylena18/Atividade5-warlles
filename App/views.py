from django.shortcuts import render
from django.http import HttpResponse

def perfil(request, nome=None):
    if nome:
        return HttpResponse(f"Perfil do usuário: {nome}")
    else:
        return HttpResponse("Perfil do usuário padrão")

# Create your views here.
