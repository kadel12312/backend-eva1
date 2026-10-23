from django.shortcuts import render
from rest_framework import viewsets
from .models import Categoria, Contacto, Tarea
from .serializers import CategoriaSerializer, ContactoSerializer, TareaSerializer

# ViewSets para la API REST (CRUD)
class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.all().order_by('id')
    serializer_class = CategoriaSerializer


class ContactoViewSet(viewsets.ModelViewSet):
    queryset = Contacto.objects.all().order_by('id')
    serializer_class = ContactoSerializer


class TareaViewSet(viewsets.ModelViewSet):
    queryset = Tarea.objects.all().order_by('-fecha_limite')
    serializer_class = TareaSerializer


# Función requerida por el handler404
def error_404_personalizado(request, exception):
    return render(request, '404.html', status=404)