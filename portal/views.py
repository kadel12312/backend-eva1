from django.shortcuts import render

def bienvenida(request):
    contexto = {
        "titulo": "Agenda Personal Inteligente",
        "usuario": "Estudiante INACAP",
        "total_pendientes": 4,
        "recordatorios": [
            {"hora": "08:30 AM", "texto": "Revisión matutina de prioridades y correos", "categoria": "Trabajo", "color": "#4f46e5"},
            {"hora": "11:00 AM", "texto": "Evaluación 1 de Backend con Django", "categoria": "Académico", "color": "#0ea5e9"},
            {"hora": "02:30 PM", "texto": "Sincronización de repositorios y commit final", "categoria": "Desarrollo", "color": "#10b981"},
            {"hora": "06:00 PM", "texto": "Planificación semanal de hitos y proyectos", "categoria": "Personal", "color": "#f59e0b"}
        ]
    }
    return render(request, "portal/index.html", contexto)

def error_404_personalizado(request, exception):
    return render(request, "404.html", status=404)