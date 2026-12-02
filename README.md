# Lechuza Strech

**Lechuza Strech** es una aplicación web desarrollada con Django para crear encuestas, publicar alternativas, registrar votos y mostrar resultados porcentuales en tiempo real. La solución toma como punto de partida el proyecto `polls` entregado y lo reorganiza para demostrar el uso de tecnologías del lado del servidor, el patrón Modelo–Vista–Template, validación de formularios, paquetes externos, datos de prueba y una interfaz reutilizable.

> **Objetivo académico.** Resolver una problemática sencilla de recopilación de opiniones mediante una aplicación Django funcional, documentada y preparada para ser ejecutada localmente o desplegada en un servicio de hosting.

## Funcionalidades implementadas

La aplicación permite explorar encuestas activas y ya publicadas, buscar por texto, filtrar por tema, abrir el detalle de una pregunta, votar mediante un formulario protegido contra CSRF, consultar resultados con porcentajes y crear nuevas encuestas con entre dos y seis alternativas. Las categorías representan mostacillas, tejidos, punch needle, punto cruz, pintura, cuentos, cultura, género y anime. La operación de voto utiliza una transacción y bloqueo de la fila seleccionada para evitar inconsistencias cuando dos solicitudes llegan al mismo tiempo.

| Módulo | Implementación | Evidencia |
|---|---|---|
| Catálogo | `IndexView`, búsqueda y paginación | `polls/views.py`, `index.html` |
| Creación | `QuestionForm` y `ChoiceFormSet` | `polls/forms.py`, `create.html` |
| Votación | `ChoiceVoteForm`, `@require_POST`, transacción atómica | `polls/views.py`, `detail.html` |
| Resultados | Conteo y porcentaje por alternativa | `ResultsView`, `results.html` |
| Persistencia | Modelos `Question` y `Choice`, relación foránea e índices | `polls/models.py`, migraciones |
| Datos de prueba | Comando con `Faker` y fixture JSON | `seed_polls.py`, `polls/fixtures/encuestas_demo.json` |
| Presentación | Template base, CSS responsivo, categorías y mensajes | `templates/polls/base.html`, `static/polls/app.css` |
| Asistencia IA | Botón en detalle, Responses API, Pydantic y manejo de errores | `polls/ai.py`, `polls/views.py`, `detail.html` |

## Instalación y ejecución local

Desde la carpeta que contiene `manage.py`, crea un entorno virtual e instala las dependencias declaradas. El archivo `requirements.txt` fija las familias de versiones de Django, Faker, WhiteNoise, Gunicorn, `openai` y `python-dotenv` que utiliza el proyecto.

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Edita .env y reemplaza OPENAI_API_KEY por tu clave real
python manage.py migrate
python manage.py seed_polls --reset --count 9 --seed 2026
python manage.py runserver
```

Después, abre `http://127.0.0.1:8000/polls/`. Elige una categoría o abre una encuesta y pulsa **Generar sugerencia con OpenAI** para probar la asistencia real. El panel administrativo queda disponible en `http://127.0.0.1:8000/admin/`; para usarlo se puede crear un usuario con `python manage.py createsuperuser`.

El comando `seed_polls` acepta `--count`, `--seed` y `--reset`. La semilla hace que el conjunto generado pueda repetirse durante una demostración o una prueba. También puede cargarse el fixture curado mediante `python manage.py loaddata encuestas_demo`; Django lo encuentra en `polls/fixtures/encuestas_demo.json`.

## Estructura y patrón MVC

Django organiza la solución mediante un flujo equivalente a MVC. Los **Models** representan la información persistida; las **Views** reciben la solicitud HTTP, consultan el ORM y coordinan el resultado; los **Templates** presentan HTML reutilizable; y `urls.py` dirige cada URL hacia la vista correspondiente. En Django, esta separación suele denominarse Modelo–Vista–Template, pero cumple la misma finalidad de separar datos, lógica de presentación y navegación.

| Responsabilidad | Archivo | Decisión técnica |
|---|---|---|
| Datos y reglas | `polls/models.py` | `Question`, `Choice`, restricciones, índices y métodos de dominio |
| Entrada y validación | `polls/forms.py` | `ModelForm`, formset inline y `ModelChoiceField` limitado a la pregunta |
| Lógica del servidor | `polls/views.py` | Vistas genéricas, filtros ORM, mensajes, transacciones y redirección PRG |
| Navegación | `polls/urls.py` | Rutas nombradas para explorar, crear, votar y consultar resultados |
| Interfaz | `polls/templates/polls/` | Template base y vistas específicas con estados vacíos y errores |
| Recursos estáticos | `polls/static/polls/app.css` | Diseño responsive, contraste visual y controles accesibles |

La validación se realiza antes de guardar. El formulario normaliza el texto y rechaza preguntas demasiado cortas; el formset exige al menos dos alternativas; y el formulario de votación limita el conjunto de opciones a las alternativas de la pregunta recibida. Este flujo sigue el mecanismo de limpieza y validación documentado por Django [1].

## Uso de inteligencia artificial y datos de prueba

La IA se utilizó como apoyo para interpretar la rúbrica, proponer la arquitectura y la interfaz, generar ideas de preguntas y alternativas, y revisar casos de validación. Las recomendaciones no se copiaron sin revisión: se contrastaron con los requisitos, se adaptaron al proyecto y se comprobaron mediante `manage.py check`, migraciones, pruebas automatizadas y revisión visual. Además, la aplicación incluye una integración real con OpenAI en el detalle de cada encuesta. El registro completo está en `docs/uso_ia.md`.

Los datos de demostración combinan un fixture revisado con el comando `seed_polls`. Este comando emplea el paquete externo `Faker`, utiliza una semilla explícita y limita la cantidad de registros para que las pruebas sean rápidas y reproducibles. La documentación de Faker recomienda usar `Faker.seed()` como método de clase para controlar la semilla [4].

## Pruebas y verificación

La aplicación incluye pruebas para modelos, listado, búsqueda, filtro por categoría, detalle, método HTTP, voto válido, voto sin alternativa, intento de votar con una alternativa ajena, porcentajes, creación, validación de alternativas y asistencia OpenAI simulada.

```bash
python manage.py check
python manage.py test -v 2
python manage.py collectstatic --noinput
```

La verificación realizada en el entorno de desarrollo produjo **20 pruebas aprobadas**, comprobación de Django sin errores y una colección de archivos estáticos correctamente generada. La evidencia visual se resume en `docs/verificacion_visual_home.md`, `docs/verificacion_visual_flujos.md` y `docs/verificacion_visual_final.md` dentro del paquete de trabajo.

## Protocolos, hosting y dominios

El navegador se comunica con Django mediante HTTP en desarrollo y debe utilizar HTTPS en producción. La solicitud llega a un servidor WSGI como Gunicorn, que ejecuta `mysite.wsgi:application`; luego Django resuelve la URL, valida la solicitud, consulta SQLite u otra base de datos configurada y devuelve HTML. El archivo `Procfile` contiene la orden de arranque WSGI.

Para un despliegue, se deben definir `DJANGO_SECRET_KEY`, `DJANGO_DEBUG=False` y `DJANGO_ALLOWED_HOSTS` mediante variables de entorno. Django recomienda revisar la lista de comprobación de despliegue, no usar `runserver` en producción y mantener la clave secreta fuera del código fuente [3]. Los archivos CSS se recopilan mediante `collectstatic` en `STATIC_ROOT`; la documentación oficial describe este paso como parte del flujo de archivos estáticos en producción [2]. WhiteNoise permite servir los archivos estáticos desde la misma aplicación cuando el hosting elegido no utiliza un servidor independiente.

El dominio se compra o administra en un registrador y se vincula al servicio de hosting mediante sus registros DNS. Una alternativa de despliegue consiste en usar un servicio PaaS con Gunicorn y una base de datos administrada; otra consiste en utilizar un servidor propio con Gunicorn, un proxy inverso y un servidor separado para archivos estáticos. En ambos casos, el certificado HTTPS, las variables de entorno, las migraciones y las copias de seguridad deben configurarse antes de publicar.

## Matriz de cumplimiento de la rúbrica

| Indicador | Evidencia en la entrega | Nivel objetivo |
|---:|---|:---:|
| 1. Variables y operaciones | Variables de consulta, conteo, porcentajes, acumulación de votos y justificación en `docs/matriz_rubrica.md` | 4 |
| 2. Instrucciones, estructuras y operadores | Condicionales, iteraciones, manejo de errores, consultas y expresiones `F` | 4 |
| 3. Paquetes externos | `Faker`, `WhiteNoise` y `Gunicorn` declarados en `requirements.txt` y usados/documentados | 4 |
| 4. Aplicación Django funcional | Crear, explorar, votar y ver resultados | 4 |
| 5. MVC | Separación de modelos, formularios, vistas, rutas y templates | 4 |
| 6. Configuración del entorno | `requirements.txt`, `.env.example`, migraciones, README y `collectstatic` | 4 |
| 7. Django Models | Campos descriptivos, relación `ForeignKey`, restricciones e índices | 4 |
| 8. Vistas y templates | Vistas genéricas, formularios, template base, CSS y estados de error | 4 |
| 9. Tecnologías del servidor | ORM, SQLite, transacciones, CSRF, mensajes y servidor WSGI | 4 |
| 10. IA como apoyo | Registro de prompts, evaluación, adaptación, validación y función real de asistencia OpenAI | 4 |
| 11. Datos de prueba con IA | Fixture revisado, `seed_polls`, semilla reproducible y pruebas | 4 |
| 12. Protocolos, hosting y dominios | Guía de flujo HTTP/HTTPS, WSGI, DNS, hosting y archivos estáticos | 4 |

## Referencias

[1]: https://docs.djangoproject.com/en/6.1/ref/forms/validation/ "Django 6.1: Form and field validation"
[2]: https://docs.djangoproject.com/en/6.1/howto/static-files/deployment/ "Django 6.1: How to deploy static files"
[3]: https://docs.djangoproject.com/en/6.1/howto/deployment/checklist/ "Django 6.1: Deployment checklist"
[4]: https://faker.readthedocs.io/en/master/fakerclass.html "Faker: Using the Faker Class"

[5]: https://developers.openai.com/api/docs/quickstart "OpenAI API: Quickstart"
[6]: https://developers.openai.com/api/docs/guides/structured-outputs "OpenAI API: Structured Outputs"
[7]: https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety "OpenAI: Best practices for API key safety"
