from django.shortcuts import render

from django.http import HttpResponse

# Create your views here.

def inicio(request): #request es la solicitud a la aplicación
    return HttpResponse("<h1> Bienvenido a la tienda de hojas de hielo</h1>")

def nosotros(request):
    return render(request,'paginas/nosotros.html')