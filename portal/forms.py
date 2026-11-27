"""
Formularios de la aplicación portal.

Todos los formularios usados para crear y modificar registros se
definen aquí (no en views.py), usando ModelForm con:
  - campos expuestos definidos explícitamente en `fields`
  - widgets personalizados con atributos HTML (class, placeholder, rows...)
"""

import re

from django import forms

from . import models as mo

str_opcion = '-- Selecciona una opción --'

# Opciones para el campo "relacion" de Contacto.
# El modelo guarda texto libre; el formulario lo limita a esta lista.
RELACIONES = [
    ('Trabajo', 'Trabajo'),
    ('Familia', 'Familia'),
    ('Amistad', 'Amistad'),
    ('Estudios', 'Estudios'),
    ('Salud', 'Salud'),
    ('Otro', 'Otro'),
]


class FormularioCategoria(forms.ModelForm):
    class Meta:
        model = mo.Categoria
        fields = [
            'nombre',
            'color_hex',
        ]
        labels = {
            'nombre': 'Nombre',
            'color_hex': 'Color',
        }
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ej: Trabajo, Universidad, Personal...',
                    'maxlength': 50,
                    'autofocus': True,
                }
            ),
            'color_hex': forms.TextInput(
                attrs={
                    'type': 'color',
                    'class': 'form-control form-control-color',
                    'title': 'Selecciona un color para la categoría',
                }
            ),
        }

    def clean_color_hex(self):
        color = self.cleaned_data['color_hex']
        if not re.fullmatch(r'#[0-9A-Fa-f]{6}', color):
            raise forms.ValidationError('El color debe tener el formato #RRGGBB.')
        return color.lower()


class FormularioContacto(forms.ModelForm):
    class Meta:
        model = mo.Contacto
        fields = [
            'nombre',
            'correo',
            'telefono',
            'relacion',
        ]
        labels = {
            'nombre': 'Nombre',
            'correo': 'Correo electrónico',
            'telefono': 'Teléfono',
            'relacion': 'Relación',
        }
        widgets = {
            'nombre': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Nombre completo del contacto...',
                    'maxlength': 100,
                    'autofocus': True,
                }
            ),
            'correo': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'nombre@correo.cl',
                }
            ),
            'telefono': forms.TextInput(
                attrs={
                    'type': 'tel',
                    'class': 'form-control',
                    'placeholder': '+56 9 1234 5678',
                    'maxlength': 15,
                }
            ),
            'relacion': forms.Select(
                choices=RELACIONES,
                attrs={
                    'class': 'form-select',
                }
            ),
        }

    def clean_telefono(self):
        telefono = self.cleaned_data.get('telefono')
        if telefono and not re.fullmatch(r'\+?[0-9 ]{8,15}', telefono):
            raise forms.ValidationError('Ingresa solo números (y opcionalmente + al inicio).')
        return telefono or None


class FormularioTarea(forms.ModelForm):
    class Meta:
        model = mo.Tarea
        fields = [
            'titulo',
            'descripcion',
            'fecha_limite',
            'estado',
            'categoria',
            'contacto_asociado',
        ]
        labels = {
            'titulo': 'Título',
            'descripcion': 'Descripción',
            'fecha_limite': 'Fecha y hora límite',
            'estado': 'Estado',
            'categoria': 'Categoría',
            'contacto_asociado': 'Contacto asociado',
        }
        widgets = {
            'titulo': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Ej: Entregar informe de avance...',
                    'maxlength': 120,
                    'autofocus': True,
                }
            ),
            'descripcion': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Detalles de la tarea (opcional)...',
                    'rows': 4,
                }
            ),
            'fecha_limite': forms.DateTimeInput(
                format='%Y-%m-%dT%H:%M',
                attrs={
                    'type': 'datetime-local',
                    'class': 'form-control',
                }
            ),
            'estado': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'categoria': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
            'contacto_asociado': forms.Select(
                attrs={
                    'class': 'form-select',
                }
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['categoria'].empty_label = str_opcion
        self.fields['contacto_asociado'].empty_label = '-- Sin contacto --'
        self.fields['fecha_limite'].input_formats = ['%Y-%m-%dT%H:%M']
