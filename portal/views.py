from django.shortcuts import render

def bienvenida(request):
    contexto = {
        "titulo": "Hola holaaaaaaaaaaaaaaa",
        "descripcion": "test: yeff yeff.",
        "modulos": ["Autenticación", "Control de Rutas", "Gestión de Errores"],
        "version": 1.0,
    }
    return render(request, "portal/index.html", contexto)

def error_404_personalizado(request, exception): #esta vaina es para cuando alguien busca una pagina inexistente
    return render(request, "404.html", status=404)#y la devuelve a la plantilla 404