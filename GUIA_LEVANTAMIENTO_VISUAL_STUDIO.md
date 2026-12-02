# Guía de levantamiento en Visual Studio Code

## 1. Requisitos

Instala **Python 3.12 o superior**, **Visual Studio Code** y la extensión oficial **Python** de Microsoft. Durante la instalación de Python en Windows, activa la opción **Add Python to PATH**.

Para comprobar que Python está disponible, abre PowerShell o una terminal y ejecuta:

```powershell
py --version
```

Si el comando `py` no existe, prueba `python --version`.

## 2. Descargar y abrir el proyecto

Descarga el ZIP actualizado de **Lechuza Strech** y extráelo en una carpeta fácil de localizar, por ejemplo `Documentos\LechuzaStrech`.

Abre Visual Studio Code, selecciona **File > Open Folder** y elige la carpeta **djangotutorial**, que es la carpeta donde se encuentra el archivo `manage.py`. No abras solamente la carpeta superior si `manage.py` queda oculto dentro de otra carpeta.

En el explorador de VS Code deberías ver `manage.py`, la carpeta `mysite`, la carpeta `polls`, `requirements.txt`, `README.md` y la documentación.

## 3. Abrir la terminal integrada

En Visual Studio Code selecciona **Terminal > New Terminal**. La terminal debe quedar ubicada en la carpeta del proyecto. Confírmalo con:

```powershell
dir manage.py
```

Si aparece un error, usa `cd` para entrar en la carpeta correcta. Por ejemplo:

```powershell
cd .\djangotutorial
```

## 4. Crear y activar el entorno virtual

En Windows PowerShell ejecuta:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Cuando se active correctamente, verás `(.venv)` al comienzo de la línea de la terminal.

Si PowerShell bloquea la activación por políticas de ejecución, ejecuta solamente en esa terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

En macOS o Linux, los comandos equivalentes son:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 5. Seleccionar el intérprete en VS Code

Presiona `Ctrl + Shift + P`, escribe **Python: Select Interpreter** y selecciona el intérprete que se encuentre dentro de `.venv`. En Windows normalmente aparece como `.venv\Scripts\python.exe`.

Este paso evita que VS Code ejecute el proyecto con otro Python que no tenga Django instalado.

## 6. Instalar las dependencias

Con el entorno virtual activo, ejecuta:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

El proyecto utiliza Django, Faker, WhiteNoise, Gunicorn, `openai` y `python-dotenv`. Faker sirve para datos de prueba; WhiteNoise ayuda con archivos estáticos; Gunicorn se utiliza como servidor WSGI; y el SDK `openai` permite consultar la asistencia editorial desde el backend.

## 7. Preparar la configuración

Copia el archivo de configuración de ejemplo:

```powershell
Copy-Item .env.example .env
```

El archivo `.env` es local y no debe publicarse en GitHub. Ábrelo en VS Code y reemplaza `OPENAI_API_KEY=pega-tu-clave-aqui` por tu clave real de OpenAI, sin comillas ni espacios adicionales. Puedes conservar `OPENAI_MODEL=gpt-4o-mini` y `OPENAI_TIMEOUT=30` para la demostración local. En producción se debe cambiar `DJANGO_SECRET_KEY`, usar `DJANGO_DEBUG=False` y configurar `DJANGO_ALLOWED_HOSTS` con el dominio real.

## 8. Crear la base de datos

Ejecuta las migraciones:

```powershell
python manage.py migrate
```

Esto crea o actualiza `db.sqlite3` con las tablas de Django y de la aplicación `polls`.

## 9. Cargar datos de demostración

Para crear nueve encuestas temáticas con alternativas y votos:

```powershell
python manage.py seed_polls --reset --count 9 --seed 2026
```

También puedes cargar el fixture revisado:

```powershell
python manage.py loaddata encuestas_demo
```

La opción `--reset` elimina las encuestas existentes antes de generar nuevamente los datos. No la uses si quieres conservar información creada manualmente.

## 10. Levantar el servidor

Ejecuta:

```powershell
python manage.py runserver
```

Cuando aparezca el mensaje `Starting development server at`, abre en el navegador:

| Función | Dirección |
|---|---|
| Catálogo principal | [http://127.0.0.1:8000/polls/](http://127.0.0.1:8000/polls/) |
| Crear encuesta | [http://127.0.0.1:8000/polls/crear/](http://127.0.0.1:8000/polls/crear/) |
| Administración | [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/) |

No cierres la terminal mientras estés usando el sistema. Para detenerlo, presiona `Ctrl + C`.

## 11. Probar la integración real con OpenAI

Con el servidor funcionando, abre `http://127.0.0.1:8000/polls/`, entra a cualquier encuesta y localiza la tarjeta **«Mejorar esta idea con IA»**. Pulsa **«Generar sugerencia con OpenAI»**. La solicitud debe regresar a la misma vista con una pregunta mejorada, entre dos y seis alternativas, una explicación y una nota inclusiva.

Si aparece el mensaje «Configura OPENAI_API_KEY», detén el servidor con `Ctrl + C`, abre `.env`, verifica que la línea tenga este formato y vuelve a iniciar el servidor:

```text
OPENAI_API_KEY=sk-tu-clave-real
OPENAI_MODEL=gpt-4o-mini
OPENAI_TIMEOUT=30
```

No escribas la clave entre comillas, no la compartas por chat y no la subas a GitHub. Si aparece un error de conexión, revisa Internet y que tu cuenta tenga acceso al modelo configurado. La clave se utiliza únicamente en Django, no en el navegador.

## 12. Crear usuario administrador, si es necesario

En otra terminal, o después de detener y volver a iniciar el servidor, activa el entorno virtual y ejecuta:

```powershell
python manage.py createsuperuser
```

Escribe el nombre de usuario, correo opcional y contraseña. Luego entra en `/admin/` para gestionar preguntas y alternativas.

## 13. Comprobar que el proyecto funciona

Antes de presentar el trabajo, ejecuta:

```powershell
python manage.py check
python manage.py test -v 2
python manage.py collectstatic --noinput
```

La versión actualizada fue verificada con **20 pruebas aprobadas**. Si aparece un error de módulo, revisa que el entorno muestre `(.venv)` y vuelve a ejecutar `python -m pip install -r requirements.txt`.

## 14. Qué mostrar en la presentación

Primero muestra el catálogo de Lechuza Strech con las encuestas de mostacillas, tejidos, punch needle, punto cruz, pintura, cuentos, cultura, género y anime. Después entra en una encuesta y pulsa **Generar sugerencia con OpenAI**. Explica que la IA se usa como apoyo editorial, revisa la respuesta y aclara que no se guarda automáticamente. Luego registra un voto, muestra los resultados porcentuales y finalmente crea una nueva pregunta desde **Crear encuesta**.

Para explicar la rúbrica, muestra `docs/matriz_rubrica.md`, `docs/uso_ia.md` y `docs/informe_entrega_final.md`. En `docs/uso_ia.md` se documenta que la IA fue apoyo para interpretar la rúbrica, diseñar la interfaz, proponer preguntas y revisar resultados. Además, la aplicación incluye una llamada real a OpenAI en la vista de detalle. La clave se mantiene local en `.env` y nunca debe incluirse en la entrega.

## Referencias

[1]: https://docs.python.org/3/library/venv.html "Python: venv — Creation of virtual environments"
[2]: https://docs.djangoproject.com/en/6.1/intro/tutorial01/ "Django 6.1: Writing your first Django app"
[3]: https://code.visualstudio.com/docs/python/environments "Visual Studio Code: Python environments"
