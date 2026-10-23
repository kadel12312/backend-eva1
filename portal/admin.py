from django.contrib import admin
from .models import Categoria, Contacto, Tarea

@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'color_hex', 'fecha_creacion')
    search_fields = ('nombre',)

@admin.register(Contacto)
class ContactoAdmin(admin.ModelAdmin):
    list_display = ('id', 'nombre', 'correo', 'telefono', 'relacion')
    search_fields = ('nombre', 'correo')

@admin.register(Tarea)
class TareaAdmin(admin.ModelAdmin):
    list_display = ('id', 'titulo', 'categoria', 'estado', 'fecha_limite', 'contacto_asociado')
    list_filter = ('estado', 'categoria')
    search_fields = ('titulo', 'descripcion')