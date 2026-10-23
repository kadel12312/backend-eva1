from rest_framework import serializers
from .models import Categoria, Contacto, Tarea

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = '__all__'


class ContactoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Contacto
        fields = '__all__'


class TareaSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.ReadOnlyField(source='categoria.nombre')
    contacto_nombre = serializers.ReadOnlyField(source='contacto_asociado.nombre')

    class Meta:
        model = Tarea
        fields = '__all__'