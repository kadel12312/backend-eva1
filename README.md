# Agenda Personal Inteligente

Proyecto individual de **Programación Backend** construido con Django 6.1, Django REST Framework y MariaDB.

Permite gestionar **tareas** organizadas por **categorías** y vinculadas a **contactos**, mediante:

- Una **API REST** (ViewSets + Router) — Evaluaciones 1 y 2.
- Un **CRUD web** con vistas basadas en clases (CBV) nativas de Django, formularios `ModelForm` con widgets personalizados y navegación entre pantallas — Evaluación 3.

---

## Tecnologías

| Herramienta | Versión |
| --- | --- |
| Python | 3.12 o superior |
| Django | 6.1.1 |
| Django REST Framework | 3.18.3 |
| MariaDB / MySQL | 10.6 o superior |
| PyMySQL (driver de base de datos) | 1.2.3 |
| python-dotenv (variables de entorno) | 1.2.4 |
| Bootstrap 5 + Bootstrap Icons | archivos locales en `static/` |

---

## Estructura del proyecto

```
backend-eva1/
├── core/                    # Configuración de Django
│   ├── __init__.py          # Registra PyMySQL como driver MySQL
│   ├── settings.py          # Lee los datos sensibles desde .env
│   └── urls.py
├── portal/                  # Aplicación principal
│   ├── models.py            # Modelo de datos: Categoria, Contacto, Tarea
│   ├── serializers.py       # Serializers de la API REST
│   ├── forms.py             # ModelForms con widgets (Evaluación 3)
│   ├── views.py             # ViewSets (API) + CBV (CRUD web) + bienvenida
│   ├── urls.py              # Rutas de la API y del CRUD web
│   ├── fixtures/            # Datos iniciales de ejemplo
│   └── templates/portal/    # Plantillas HTML
│       ├── base.html        # Plantilla base con menú de navegación
│       ├── bienvenida.html  # Vista pública
│       ├── parciales/       # Campo de formulario y paginación reutilizables
│       ├── categorias/      # lista, detalle, formulario, eliminar
│       ├── contactos/       # lista, detalle, formulario, eliminar
│       └── tareas/          # lista, detalle, formulario, eliminar
├── scripts/
│   ├── 01_crear_base_datos.sql
│   └── 02_crear_usuario_permisos.sql
├── static/                  # CSS, JS y fuentes (Bootstrap + estilos propios)
├── templates/404.html       # Página de error personalizada
├── .env.example             # Plantilla del archivo de entorno
├── requirements.txt
└── manage.py
```

---

## Modelo de datos

| Entidad | Campos | Relaciones |
| --- | --- | --- |
| **Categoria** | `nombre` (único), `color_hex`, `fecha_creacion` | Una categoría tiene muchas tareas |
| **Contacto** | `nombre`, `correo` (único), `telefono`, `relacion` | Un contacto puede estar vinculado a muchas tareas |
| **Tarea** | `titulo`, `descripcion`, `fecha_limite`, `estado`, `fecha_creacion` | `categoria` → Categoria (`CASCADE`), `contacto_asociado` → Contacto (`SET_NULL`, opcional) |

- Si se elimina una **categoría**, también se eliminan sus tareas (`on_delete=CASCADE`). La pantalla de confirmación lo advierte.
- Si se elimina un **contacto**, sus tareas se conservan y quedan sin contacto (`on_delete=SET_NULL`).

---

## Instalación paso a paso

### 1. Clonar el repositorio

```bash
git clone https://github.com/kadel12312/backend-eva1.git
cd backend-eva1
```

### 2. Crear y activar el ambiente virtual

```bash
python -m venv .venv
# Windows (PowerShell)
.venv\Scripts\Activate
# Linux / macOS
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Crear la base de datos y el usuario

Ejecutar los scripts **como root** en MariaDB/MySQL, en este orden:

```bash
mysql -u root -p < scripts/01_crear_base_datos.sql
mysql -u root -p < scripts/02_crear_usuario_permisos.sql
```

(También se pueden abrir y ejecutar desde HeidiSQL, DBeaver o MySQL Workbench.)

| Script | Qué hace |
| --- | --- |
| `01_crear_base_datos.sql` | Crea la base `agenda_db` con codificación `utf8mb4` |
| `02_crear_usuario_permisos.sql` | Crea el usuario `admin_agenda@localhost` y le da permisos **solo** sobre `agenda_db` |

### 5. Configurar el archivo `.env`

Copiar `.env.example` como `.env` (junto a `manage.py`) y completar los valores:

```env
SECRET_KEY=una-clave-secreta-larga-y-aleatoria
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
DB_NAME=agenda_db
DB_USER=admin_agenda
DB_PASSWORD=AgendaPass2026!
DB_HOST=127.0.0.1
DB_PORT=3306
```

Para generar una `SECRET_KEY` nueva:

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

> El archivo `.env` está en `.gitignore`: nunca se sube al repositorio. `settings.py` lo lee con `python-dotenv`.

### 6. Aplicar migraciones y cargar datos de ejemplo

```bash
python manage.py migrate
python manage.py loaddata datos_iniciales
```

`datos_iniciales` carga 5 categorías, 4 contactos y 8 tareas de ejemplo.

### 7. (Opcional) Crear un superusuario para el admin de Django

```bash
python manage.py createsuperuser
```

### 8. Iniciar el servidor

```bash
python manage.py runserver
```

Abrir http://127.0.0.1:8000/

---

## CRUD web con vistas basadas en clases (Evaluación 3)

Cada entidad del modelo tiene las **5 vistas obligatorias**, todas CBV nativas de Django (`django.views.generic`):

| Entidad | ListView | DetailView | CreateView | UpdateView | DeleteView |
| --- | --- | --- | --- | --- | --- |
| Categoria | `ListadoCategorias` | `DetalleCategoria` | `CrearCategoria` | `ActualizarCategoria` | `EliminarCategoria` |
| Contacto | `ListadoContactos` | `DetalleContacto` | `CrearContacto` | `ActualizarContacto` | `EliminarContacto` |
| Tarea | `ListadoTareas` | `DetalleTarea` | `CrearTarea` | `ActualizarTarea` | `EliminarTarea` |

No se omitió ninguna vista, así que no hay vistas que justificar.

Características:

- **ListView**: tabla con búsqueda (`?q=`), paginación de 10 registros y botones Ver / Editar / Eliminar. Tareas además se filtra por estado (`?estado=`).
- **DetailView**: muestra todos los campos y los registros relacionados (por ejemplo, las tareas de una categoría).
- **CreateView / UpdateView**: usan los formularios de `forms.py`, muestran los errores de validación junto a cada campo y un mensaje de confirmación al guardar (`SuccessMessageMixin`).
- **DeleteView**: pide **confirmación previa** en una pantalla propia, advierte qué pasará con los registros relacionados y solo elimina al enviar el formulario por POST.

### Rutas del CRUD web (`portal/urls.py`)

| Acción | Categorías | Contactos | Tareas |
| --- | --- | --- | --- |
| Listar | `/categorias/` | `/contactos/` | `/tareas/` |
| Crear | `/categorias/crear/` | `/contactos/crear/` | `/tareas/crear/` |
| Detalle | `/categorias/<id>/` | `/contactos/<id>/` | `/tareas/<id>/` |
| Editar | `/categorias/<id>/editar/` | `/contactos/<id>/editar/` | `/tareas/<id>/editar/` |
| Eliminar | `/categorias/<id>/eliminar/` | `/contactos/<id>/eliminar/` | `/tareas/<id>/eliminar/` |

Nombres de ruta (para `{% url %}`): `listado_<entidad>s`, `crear_<entidad>`, `detalle_<entidad>`, `editar_<entidad>`, `eliminar_<entidad>`. Por ejemplo, `listado_tareas` o `editar_contacto`.

### Vista pública

| Ruta | Vista | Descripción |
| --- | --- | --- |
| `/` | `bienvenida` | Página de bienvenida con resumen (tareas sin completar, totales) y próximas actividades |

### Navegación

- Menú superior presente en todas las páginas: **Inicio, Tareas, Categorías, Contactos**, un menú **Nuevo** (crear tarea, categoría o contacto) y un acceso a la **API**.
- Migas de pan (*breadcrumbs*) en detalle, formularios y confirmación de borrado.
- Botones **Volver / Editar / Eliminar / Cancelar** en cada pantalla, y enlaces entre registros relacionados (tarea → categoría → contacto).

---

## Formularios (`portal/forms.py`)

Todos los formularios se definen en `forms.py`. Ninguno se define en `views.py` y no se usan formularios automáticos sin personalizar. Cada uno:

- Hereda de `forms.ModelForm`.
- Define explícitamente los campos expuestos en `fields`.
- Personaliza los controles con `widgets` y atributos HTML.

| Formulario | Campo | Widget | Atributos |
| --- | --- | --- | --- |
| `FormularioCategoria` | `nombre` | `TextInput` | `class`, `placeholder`, `maxlength`, `autofocus` |
| | `color_hex` | `TextInput` (`type="color"`) | `class`, `title` |
| `FormularioContacto` | `nombre` | `TextInput` | `class`, `placeholder`, `maxlength`, `autofocus` |
| | `correo` | `EmailInput` | `class`, `placeholder` |
| | `telefono` | `TextInput` (`type="tel"`) | `class`, `placeholder`, `maxlength` |
| | `relacion` | `Select` (opciones definidas en el formulario) | `class` |
| `FormularioTarea` | `titulo` | `TextInput` | `class`, `placeholder`, `maxlength`, `autofocus` |
| | `descripcion` | `Textarea` | `class`, `placeholder`, `rows` |
| | `fecha_limite` | `DateTimeInput` (`type="datetime-local"`) | `class`, `format` |
| | `estado` | `Select` | `class` |
| | `categoria` | `Select` | `class` + `empty_label` |
| | `contacto_asociado` | `Select` | `class` + `empty_label` |

Validaciones adicionales en el formulario: formato `#RRGGBB` del color, formato del teléfono, nombre de categoría y correo únicos (heredado del modelo).

**Separación de responsabilidades:** `models.py` define los datos, `forms.py` cómo se capturan, `views.py` la lógica (las CBV solo indican `form_class`) y las plantillas la presentación.

---

## API REST (Evaluaciones 1 y 2)

Construida con `ModelSerializer` + `ModelViewSet` + `DefaultRouter`. Todos los recursos tienen CRUD completo (GET, POST, PUT, PATCH, DELETE).

| Recurso | Listado / Crear | Detalle / Editar / Eliminar |
| --- | --- | --- |
| Categorías | `/api/categorias/` | `/api/categorias/<id>/` |
| Contactos | `/api/contactos/` | `/api/contactos/<id>/` |
| Tareas | `/api/tareas/` | `/api/tareas/<id>/` |

La raíz navegable de la API está en `/api/`.

---

## Evidencias

El archivo de evidencias (`evidencias_eva3.pdf`) está en este repositorio, junto a este README. Cada captura muestra la **URL en el navegador** y el **terminal** con la solicitud HTTP, la ruta procesada y el código de respuesta de Django. Por ejemplo:

```
[27/Nov/2026 10:15:02] "GET /tareas/ HTTP/1.1" 200 14160
[27/Nov/2026 10:15:40] "POST /tareas/crear/ HTTP/1.1" 302 0
```

Incluye: vista pública de bienvenida, ListView, DetailView, CreateView, UpdateView, DeleteView (confirmación y resultado), navegación entre pantallas y la API REST.
