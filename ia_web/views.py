# views.py — Contiene todas las vistas (funciones) del sitio
# Cada vista recibe una solicitud HTTP y devuelve una página HTML

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib import messages


# Vista de la página principal (landing page)
# No requiere login — es pública
def landing(request):
    return render(request, 'landing.html')


# Vista del formulario de login
# Si el usuario ya está logueado, lo redirige al dashboard
def login_view(request):
    if request.user.is_authenticated:
        return redirect('contenido')
    
    # Si el formulario fue enviado (POST), verifica usuario y contraseña
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        # authenticate() verifica si el usuario existe en la base de datos
        user = authenticate(request, username=username, password=password)
        
        if user:
            # login() inicia la sesión del usuario
            login(request, user)
            return redirect('contenido')
        else:
            # Si los datos son incorrectos, muestra un mensaje de error
            messages.error(request, 'Usuario o contraseña incorrectos.')
    
    return render(request, 'login.html')


# Vista del dashboard principal
# @login_required redirige al login si el usuario no está autenticado
@login_required
def contenido(request):
    return render(request, 'contenido.html')


# Vista de la página de definición de Inteligencia Artificial
# Solo accesible para usuarios logueados
@login_required
def ia_definicion(request):
    return render(request, 'ia.html')


# Vista de la página de Redes Neuronales Artificiales
# Solo accesible para usuarios logueados
@login_required
def redes_neuronales(request):
    return render(request, 'redes_neuronales.html')


# Vista de la página de Tipos de Redes Neuronales
# Solo accesible para usuarios logueados
@login_required
def tipos_redes(request):
    return render(request, 'tipos_redes.html')

