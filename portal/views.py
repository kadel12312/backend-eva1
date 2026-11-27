from django.contrib.messages.views import SuccessMessageMixin
from django.db.models import Count, Q
from django.shortcuts import render
from django.urls import reverse_lazy
from django.utils import timezone
from django.views.generic import CreateView, DeleteView, DetailView, ListView, UpdateView
from rest_framework import viewsets

from . import forms as fo
from . import models as mod
from . import serializers as ser


# =====================================================
# Vista pública: página de bienvenida
# =====================================================
def bienvenida(request):
    ahora = timezone.now()
    pendientes = mod.Tarea.objects.exclude(estado='COMPLETADA')
    contexto = {
        'titulo': 'Agenda Personal Inteligente',
        'total_pendientes': pendientes.count(),
        'total_tareas': mod.Tarea.objects.count(),
        'total_categorias': mod.Categoria.objects.count(),
        'total_contactos': mod.Contacto.objects.count(),
        'proximas': pendientes.filter(fecha_limite__gte=ahora)
                              .select_related('categoria')
                              .order_by('fecha_limite')[:5],
    }
    return render(request, 'portal/bienvenida.html', contexto)


# =====================================================
# API REST (ViewSets) - evaluaciones anteriores
# =====================================================
class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = mod.Categoria.objects.all().order_by('id')
    serializer_class = ser.CategoriaSerializer


class ContactoViewSet(viewsets.ModelViewSet):
    queryset = mod.Contacto.objects.all().order_by('id')
    serializer_class = ser.ContactoSerializer


class TareaViewSet(viewsets.ModelViewSet):
    queryset = mod.Tarea.objects.all().order_by('-fecha_limite')
    serializer_class = ser.TareaSerializer


# =====================================================
# CRUD web: Categoría
# =====================================================
class ListadoCategorias(ListView):
    model = mod.Categoria
    template_name = 'portal/categorias/lista_categorias.html'
    context_object_name = 'categorias'
    paginate_by = 10

    def get_queryset(self):
        queryset = mod.Categoria.objects.annotate(num_tareas=Count('tareas')).order_by('nombre')
        busqueda = self.request.GET.get('q', '').strip()
        if busqueda:
            queryset = queryset.filter(nombre__icontains=busqueda)
        return queryset


class DetalleCategoria(DetailView):
    model = mod.Categoria
    template_name = 'portal/categorias/detalle_categoria.html'
    context_object_name = 'categoria'

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['tareas'] = self.object.tareas.select_related('contacto_asociado').order_by('fecha_limite')
        return contexto


class CrearCategoria(SuccessMessageMixin, CreateView):
    model = mod.Categoria
    form_class = fo.FormularioCategoria
    template_name = 'portal/categorias/formulario_categoria.html'
    success_url = reverse_lazy('listado_categorias')
    success_message = 'Categoría "%(nombre)s" creada correctamente.'


class ActualizarCategoria(SuccessMessageMixin, UpdateView):
    model = mod.Categoria
    form_class = fo.FormularioCategoria
    template_name = 'portal/categorias/formulario_categoria.html'
    success_message = 'Categoría "%(nombre)s" actualizada correctamente.'

    def get_success_url(self):
        return reverse_lazy('detalle_categoria', kwargs={'pk': self.object.pk})


class EliminarCategoria(SuccessMessageMixin, DeleteView):
    model = mod.Categoria
    template_name = 'portal/categorias/eliminar_categoria.html'
    context_object_name = 'categoria'
    success_url = reverse_lazy('listado_categorias')
    success_message = 'Categoría eliminada correctamente.'


# =====================================================
# CRUD web: Contacto
# =====================================================
class ListadoContactos(ListView):
    model = mod.Contacto
    template_name = 'portal/contactos/lista_contactos.html'
    context_object_name = 'contactos'
    paginate_by = 10

    def get_queryset(self):
        queryset = mod.Contacto.objects.annotate(num_tareas=Count('tareas')).order_by('nombre')
        busqueda = self.request.GET.get('q', '').strip()
        if busqueda:
            queryset = queryset.filter(
                Q(nombre__icontains=busqueda) | Q(correo__icontains=busqueda) | Q(relacion__icontains=busqueda)
            )
        return queryset


class DetalleContacto(DetailView):
    model = mod.Contacto
    template_name = 'portal/contactos/detalle_contacto.html'
    context_object_name = 'contacto'

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['tareas'] = self.object.tareas.select_related('categoria').order_by('fecha_limite')
        return contexto


class CrearContacto(SuccessMessageMixin, CreateView):
    model = mod.Contacto
    form_class = fo.FormularioContacto
    template_name = 'portal/contactos/formulario_contacto.html'
    success_url = reverse_lazy('listado_contactos')
    success_message = 'Contacto "%(nombre)s" creado correctamente.'


class ActualizarContacto(SuccessMessageMixin, UpdateView):
    model = mod.Contacto
    form_class = fo.FormularioContacto
    template_name = 'portal/contactos/formulario_contacto.html'
    success_message = 'Contacto "%(nombre)s" actualizado correctamente.'

    def get_success_url(self):
        return reverse_lazy('detalle_contacto', kwargs={'pk': self.object.pk})


class EliminarContacto(SuccessMessageMixin, DeleteView):
    model = mod.Contacto
    template_name = 'portal/contactos/eliminar_contacto.html'
    context_object_name = 'contacto'
    success_url = reverse_lazy('listado_contactos')
    success_message = 'Contacto eliminado correctamente.'


# =====================================================
# CRUD web: Tarea
# =====================================================
class ListadoTareas(ListView):
    model = mod.Tarea
    template_name = 'portal/tareas/lista_tareas.html'
    context_object_name = 'tareas'
    paginate_by = 10

    def get_queryset(self):
        queryset = mod.Tarea.objects.select_related('categoria', 'contacto_asociado').order_by('fecha_limite')
        busqueda = self.request.GET.get('q', '').strip()
        estado = self.request.GET.get('estado', '').strip()
        if busqueda:
            queryset = queryset.filter(Q(titulo__icontains=busqueda) | Q(descripcion__icontains=busqueda))
        if estado:
            queryset = queryset.filter(estado=estado)
        return queryset

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto['estados'] = mod.Tarea.ESTADOS
        contexto['estado_actual'] = self.request.GET.get('estado', '')
        return contexto


class DetalleTarea(DetailView):
    model = mod.Tarea
    template_name = 'portal/tareas/detalle_tarea.html'
    context_object_name = 'tarea'


class CrearTarea(SuccessMessageMixin, CreateView):
    model = mod.Tarea
    form_class = fo.FormularioTarea
    template_name = 'portal/tareas/formulario_tarea.html'
    success_url = reverse_lazy('listado_tareas')
    success_message = 'Tarea "%(titulo)s" creada correctamente.'


class ActualizarTarea(SuccessMessageMixin, UpdateView):
    model = mod.Tarea
    form_class = fo.FormularioTarea
    template_name = 'portal/tareas/formulario_tarea.html'
    success_message = 'Tarea "%(titulo)s" actualizada correctamente.'

    def get_success_url(self):
        return reverse_lazy('detalle_tarea', kwargs={'pk': self.object.pk})


class EliminarTarea(SuccessMessageMixin, DeleteView):
    model = mod.Tarea
    template_name = 'portal/tareas/eliminar_tarea.html'
    context_object_name = 'tarea'
    success_url = reverse_lazy('listado_tareas')
    success_message = 'Tarea eliminada correctamente.'


# =====================================================
# Página de error 404 personalizada (handler404)
# =====================================================
def error_404_personalizado(request, exception):
    return render(request, '404.html', status=404)
