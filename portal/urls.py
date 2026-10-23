from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CategoriaViewSet, ContactoViewSet, TareaViewSet

router = DefaultRouter()
router.register(r'categorias', CategoriaViewSet, basename='categoria')
router.register(r'contactos', ContactoViewSet, basename='contacto')
router.register(r'tareas', TareaViewSet, basename='tarea')

urlpatterns = [
    path('api/', include(router.urls)),
]