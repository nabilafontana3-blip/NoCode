# urls.py — Define las rutas (URLs) de la aplicación
# Cada path() conecta una URL con una vista específica

from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Página principal — pública
    path('', views.landing, name='landing'),
    
    # Formulario de login — pública
    path('login/', views.login_view, name='login'),
    
    # Logout — cierra la sesión y redirige al inicio
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    
    # Dashboard — requiere login
    path('contenido/', views.contenido, name='contenido'),
    
    # Definición de Inteligencia Artificial — requiere login
    path('ia/', views.ia_definicion, name='ia'),
    
    # Redes Neuronales Artificiales — requiere login
    path('redes-neuronales/', views.redes_neuronales, name='redes_neuronales'),
    
    # Tipos de Redes Neuronales — requiere login
    path('tipos-redes/', views.tipos_redes, name='tipos_redes'),
]
