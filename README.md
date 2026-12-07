# Mi proyecto Flask

## Descripción
Este proyecto es una aplicación web desarrollada con Python y Flask como parte de las prácticas del módulo M2S1.

## Requisitos
- Python
- Flask
- Visual Studio Code

## Instalación

1. Abrir la carpeta del proyecto en Visual Studio Code.
2. Crear el entorno virtual:

   ```powershell
   python -m venv .venv
   ```

3. Activar el entorno virtual:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

4. Instalar las dependencias:

   ```powershell
   python -m pip install -r requirements.txt
   ```

## Ejecución

Ejecutar la aplicación:

```powershell
python app.py
```

Abrir en el navegador:

http://127.0.0.1:5000/

## Estructura del proyecto
- `app.py`: archivo principal.
- `templates/`: plantillas HTML.
- `static/`: archivos CSS y otros recursos estáticos.
- `requirements.txt`: dependencias.
- `.gitignore`: archivos excluidos de Git.

## Actividad clave 3: Lista de tareas

Aplicación web desarrollada con Flask para crear, visualizar, editar y eliminar tareas.

**Regla de negocio:** una tarea no se puede completar sin tener una fecha límite.

### Cómo ejecutar el proyecto

1. Activa el entorno virtual.
2. Copia `.env.example` como `.env` y escribe tu SECRET_KEY.
3. Ejecuta:

```bash
flask --app app run --debug

## Autor
Flores Gutierrez Christopher.

## Módulo
M2S1 - Frameworks