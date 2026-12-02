# Matriz de evidencias de la rúbrica

Esta matriz conecta la rúbrica entregada con evidencias observables del proyecto. La calificación final corresponde al criterio docente; la implementación se diseñó para demostrar el nivel **4 - Destacado** en cada indicador.

| N.º | Indicador | Evidencia técnica | Cómo se demuestra el nivel destacado |
|---:|---|---|---|
| 1 | Identifica variables y operaciones del lenguaje | `polls/views.py` usa `search_term`, `total_votes`, `choice_count`, `vote_total` y `percentage`. `polls/models.py` contiene `was_published_recently()` y `total_votes`. | Las variables tienen nombres semánticos y representan búsqueda, conteo, acumulación, división porcentual y comparación de fechas. Las decisiones están explicadas en el README. |
| 2 | Codifica instrucciones, estructuras y operadores | Se utilizan clases, funciones, `if`, `for`, `try` implícito mediante validación, expresiones `Q`, `F`, comprensión de listas y redirecciones. | La lógica está separada por responsabilidad, contempla entradas inválidas, métodos HTTP y el patrón Post/Redirect/Get. |
| 3 | Utiliza paquetes externos | `requirements.txt` declara Django, Faker, WhiteNoise, Gunicorn, `openai` y `python-dotenv`. `seed_polls.py` importa y utiliza `Faker`; `polls/ai.py` utiliza el SDK de OpenAI; `settings.py` integra WhiteNoise y variables de entorno; `Procfile` utiliza Gunicorn. | Cada paquete tiene una función pertinente: framework, datos de prueba, archivos estáticos y servidor WSGI. La elección se encuentra justificada. |
| 4 | Implementa una aplicación sencilla en Django | El flujo completo se encuentra en `polls/urls.py`, `views.py`, formularios y templates: explorar por categorías, crear, votar, consultar resultados y solicitar asistencia editorial con OpenAI. | La aplicación es funcional y organizada, con búsqueda, paginación, validación, mensajes, estadísticas, resultados porcentuales y manejo de estados vacíos. |
| 5 | Aplica MVC | `models.py` gestiona datos; `forms.py` gestiona entrada y validación; `views.py` coordina solicitudes; `templates/` presenta la interfaz; `urls.py` enruta. | La separación favorece mantenimiento: las plantillas no contienen consultas complejas y las vistas no mezclan HTML con reglas de presentación. |
| 6 | Configura correctamente el entorno Django | `requirements.txt`, `.env.example`, `settings.py`, migraciones, `README.md` y comandos de instalación. | El entorno se puede reconstruir con pasos documentados, variables configurables, `migrate`, `check`, `collectstatic` y un servidor WSGI preparado. |
| 7 | Implementa Django Models | `Question` y `Choice` contienen campos descriptivos, categoría temática, relación `ForeignKey`, `related_name`, índices, ordenamiento, restricción de unicidad y contador de votos no negativo. | Los modelos representan el dominio, protegen la integridad de datos y explican sus responsabilidades mediante docstrings y metadatos. |
| 8 | Implementa vistas y templates | `IndexView`, `DetailView`, `ResultsView`, `create_question`, `ai_assistant` y `vote`; template base, catálogo, detalle, creación y resultados. | Las vistas se integran con templates reutilizables, mensajes, errores, accesibilidad básica, estilos responsive y enlaces nombrados. |
| 9 | Utiliza tecnologías del lado del servidor | ORM con filtros y agregaciones, SQLite, transacciones, `select_for_update`, CSRF, mensajes, archivos estáticos, WhiteNoise, Gunicorn y conexión backend con OpenAI. | Se eligen soluciones de servidor pertinentes al problema y se explica el flujo HTTP/HTTPS, WSGI, persistencia y archivos estáticos. |
| 10 | Utiliza herramientas de IA como apoyo | `docs/uso_ia.md` registra prompts de requisitos, diseño, datos, decisiones, descartes y verificación; `polls/ai.py` y `ai_assistant` muestran una integración real con OpenAI. | La IA se usa como apoyo editorial y de desarrollo, sus resultados se solicitan con formato estructurado, se validan y se revisan antes de presentarlos o aplicarlos. |
| 11 | Genera y utiliza datos de prueba mediante IA | `polls/fixtures/encuestas_demo.json` contiene preguntas revisadas de manualidades y cultura; `seed_polls.py` genera datos variados con `Faker`, semilla y votos deterministas; `tests.py` comprueba distintos escenarios. | Hay datos representativos de mostacillas, tejidos, punch needle, punto cruz, pintura, cuentos, cultura, género y anime, con un procedimiento repetible para preparar la demostración. Faker recomienda controlar la semilla con `Faker.seed()` [2]. |
| 12 | Relaciona la solución con protocolos, hosting y dominios | README explica HTTP/HTTPS, WSGI, Gunicorn, `STATIC_ROOT`, `collectstatic`, WhiteNoise, DNS, hosting y variables de entorno. | Se relaciona cada componente con el despliegue y se proponen alternativas PaaS o servidor propio. Django recomienda revisar seguridad, no usar `runserver` en producción y mantener la clave secreta fuera del repositorio [1]. |

## Evidencias de ejecución

| Comprobación | Resultado |
|---|---|
| `python3 manage.py check` | Sin errores del sistema Django. |
| `python3 manage.py makemigrations polls` | Migración `0003_question_category.py` generada para las categorías temáticas. |
| `python3 manage.py migrate` | Migraciones aplicadas correctamente. |
| `python3 manage.py seed_polls --reset --count 9 --seed 2026` | 9 encuestas temáticas y 36 alternativas generadas. |
| `python3 manage.py test -v 1` | 20 pruebas aprobadas, incluyendo OpenAI simulado. |
| `python3 manage.py collectstatic --noinput` | 131 archivos estáticos copiados al directorio de producción local. |
| Revisión visual local | Catálogo, detalle de votación y formulario de creación renderizados correctamente. |

## Referencias

[1]: https://docs.djangoproject.com/en/6.1/howto/deployment/checklist/ "Django 6.1: Deployment checklist"
[2]: https://faker.readthedocs.io/en/master/fakerclass.html "Faker: Using the Faker Class"
