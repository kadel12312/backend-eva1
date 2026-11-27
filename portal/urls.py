from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views

# =====================================================
# API REST (ViewSets + Router)
# =====================================================
router = DefaultRouter()
router.register(r'categorias', views.CategoriaViewSet, basename='categoria')
router.register(r'contactos', views.ContactoViewSet, basename='contacto')
router.register(r'tareas', views.TareaViewSet, basename='tarea')

urlpatterns = [
    # Vista pública
    path('', views.bienvenida, name='bienvenida'),

    # API REST
    path('api/', include(router.urls)),

    # CRUD Categorías
    path('categorias/', views.ListadoCategorias.as_view(), name='listado_categorias'),
    path('categorias/crear/', views.CrearCategoria.as_view(), name='crear_categoria'),
    path('categorias/<int:pk>/', views.DetalleCategoria.as_view(), name='detalle_categoria'),
    path('categorias/<int:pk>/editar/', views.ActualizarCategoria.as_view(), name='editar_categoria'),
    path('categorias/<int:pk>/eliminar/', views.EliminarCategoria.as_view(), name='eliminar_categoria'),

    # CRUD Contactos
    path('contactos/', views.ListadoContactos.as_view(), name='listado_contactos'),
    path('contactos/crear/', views.CrearContacto.as_view(), name='crear_contacto'),
    path('contactos/<int:pk>/', views.DetalleContacto.as_view(), name='detalle_contacto'),
    path('contactos/<int:pk>/editar/', views.ActualizarContacto.as_view(), name='editar_contacto'),
    path('contactos/<int:pk>/eliminar/', views.EliminarContacto.as_view(), name='eliminar_contacto'),

    # CRUD Tareas
    path('tareas/', views.ListadoTareas.as_view(), name='listado_tareas'),
    path('tareas/crear/', views.CrearTarea.as_view(), name='crear_tarea'),
    path('tareas/<int:pk>/', views.DetalleTarea.as_view(), name='detalle_tarea'),
    path('tareas/<int:pk>/editar/', views.ActualizarTarea.as_view(), name='editar_tarea'),
    path('tareas/<int:pk>/eliminar/', views.EliminarTarea.as_view(), name='eliminar_tarea'),
]
