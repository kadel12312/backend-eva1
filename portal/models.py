from django.db import models

class Categoria(models.Model):
    nombre = models.CharField(max_length=50, unique=True)
    color_hex = models.CharField(max_length=7, default="#4f46e5")
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class Contacto(models.Model):
    nombre = models.CharField(max_length=100)
    correo = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15, blank=True, null=True)
    relacion = models.CharField(max_length=50, default="Trabajo")

    def __str__(self):
        return f"{self.nombre} ({self.relacion})"


class Tarea(models.Model):
    ESTADOS = [
        ('PENDIENTE', 'Pendiente'),
        ('EN_PROCESO', 'En Proceso'),
        ('COMPLETADA', 'Completada'),
    ]

    titulo = models.CharField(max_length=120)
    descripcion = models.TextField(blank=True, null=True)
    fecha_limite = models.DateTimeField()
    estado = models.CharField(max_length=20, choices=ESTADOS, default='PENDIENTE')
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='tareas')
    contacto_asociado = models.ForeignKey(Contacto, on_delete=models.SET_NULL, null=True, blank=True, related_name='tareas')
    fecha_creacion = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.titulo} - {self.estado}"