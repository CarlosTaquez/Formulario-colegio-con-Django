# taller_formularios_nombre_estudiantes (Django)

Proyecto Django con 2 aplicaciones:
- `asistencia`: registra asistencia
- `solicitudes`: registra solicitudes (incluye carga de archivo)

## Requisitos
- Python 3.x
- Django 5.x

## Configuración de archivos subidos
El proyecto usa:
- `MEDIA_ROOT`: `media/` (en la raíz del proyecto)
- `MEDIA_URL`: `/media/`

En desarrollo, Django sirve automáticamente los archivos desde `MEDIA_URL`.

## Ejecución
1. En la carpeta donde está `manage.py` (misma carpeta que este `README.md`):
2. Crear migraciones (si hace falta):
   - `python manage.py makemigrations`
3. Aplicar migraciones:
   - `python manage.py migrate`
4. Crear superusuario:
   - `python manage.py createsuperuser`
5. Levantar el servidor:
   - `python manage.py runserver`

## Rutas
- Formulario asistencia: `http://127.0.0.1:8000/asistencia/`
- Confirmación asistencia: `http://127.0.0.1:8000/asistencia/confirmacion/`
- Formulario solicitudes: `http://127.0.0.1:8000/solicitudes/`
- Confirmación solicitudes: `http://127.0.0.1:8000/solicitudes/confirmacion/`

Admin:
- `http://127.0.0.1:8000/admin/`

