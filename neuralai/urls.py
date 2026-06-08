# urls.py principal — Archivo de rutas del proyecto completo
# Conecta las URLs del proyecto con las URLs de cada aplicación

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Panel de administración de Django — solo para superusuarios
    path('admin/', admin.site.urls),
    
    # Incluye todas las URLs de la app ia_web
    # Esto delega el manejo de rutas a ia_web/urls.py
    path('', include('ia_web.urls')),
]


