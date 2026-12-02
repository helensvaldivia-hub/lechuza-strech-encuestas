# Informe final de entrega: Lechuza Strech

## 1. Resultado

Se transformó el proyecto inicial de encuestas en una aplicación Django funcional denominada **Lechuza Strech**. La entrega conserva la estructura del proyecto original, pero incorpora un flujo completo para explorar, buscar, crear, votar y consultar resultados de encuestas. También incluye validaciones, documentación, datos de prueba, pruebas automatizadas, configuración reproducible y una interfaz responsiva.

La implementación está orientada al nivel **4 - Destacado** de la escala entregada. La nota definitiva depende de la revisión del docente y de la demostración que se realice en el entorno de evaluación; la matriz de evidencias está en `docs/matriz_rubrica.md`.

## 2. Mejoras principales

| Área | Mejora realizada |
|---|---|
| Modelos | Descripción, estado activo, fechas de auditoría, índices, relación explícita, ordenamiento, votos no negativos y restricción de alternativas duplicadas. |
| Formularios | Pregunta, formset de 2–6 alternativas y formulario de votación limitado a la encuesta seleccionada. |
| Vistas | Catálogo con búsqueda y paginación, detalle, creación, resultados porcentuales y voto protegido con transacción. |
| Interfaz | Template base, navegación, mensajes, estados vacíos, barras de progreso y CSS responsive en español. |
| Paquetes externos | Faker para datos de prueba, WhiteNoise para estáticos y Gunicorn para WSGI. |
| IA | Botón de asistencia OpenAI, respuesta estructurada validada, manejo de errores, registro de prompts y documentación en `docs/uso_ia.md`. |
| Despliegue | `requirements.txt`, `.env.example`, `Procfile`, `STATIC_ROOT`, `collectstatic` y guía de protocolos, hosting y dominios. |

## 3. Evidencias de ejecución

Las comprobaciones finales se realizaron sobre el proyecto después de aplicar las migraciones. El sistema Django no informó errores, no quedaron migraciones pendientes, el generador creó encuestas temáticas, el fixture cargó objetos y las 20 pruebas automatizadas finalizaron correctamente. La colección de archivos estáticos se generó sin errores.

```text
System check identified no issues (0 silenced).
No changes detected
Ran 20 tests in 0.365s
OK
Datos listos para Lechuza Strech: 9 encuestas y 36 alternativas.
Installed 8 object(s) from 1 fixture(s)
```

La revisión visual confirmó las rutas `/polls/`, `/polls/2/`, `/polls/2/resultados/` y `/polls/crear/`. Las evidencias textuales se encuentran en `docs/verificacion_visual_home.md`, `docs/verificacion_visual_flujos.md` y `docs/verificacion_visual_final.md`.

## 4. Ejecución para la demostración

```bash
cd djangotutorial
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_polls --reset --count 9 --seed 2026
python manage.py runserver
```

La aplicación queda disponible en `http://127.0.0.1:8000/polls/`. Para mostrar la creación, se puede ingresar a `/polls/crear/`; para mostrar resultados, abrir una tarjeta y seleccionar una alternativa. Las migraciones, los tests y la colección de archivos estáticos deben ejecutarse antes de una publicación formal. Django recomienda no utilizar `runserver` en producción y revisar la configuración de seguridad antes del despliegue [1].

## 5. Uso responsable de IA

La IA se usó como apoyo para interpretar la rúbrica, proponer la interfaz, sugerir datos de prueba y revisar casos de validación. Además, la vista de detalle incluye una llamada real a la Responses API de OpenAI: el backend envía la pregunta y el tema, recibe una respuesta estructurada y la valida antes de mostrarla. La clave permanece en `.env` y nunca se expone al navegador. El registro detallado está en `docs/uso_ia.md`.

## 6. Referencias técnicas

[1]: https://docs.djangoproject.com/en/6.1/howto/deployment/checklist/ "Django 6.1: Deployment checklist"
[2]: https://docs.djangoproject.com/en/6.1/howto/static-files/deployment/ "Django 6.1: How to deploy static files"
[3]: https://docs.djangoproject.com/en/6.1/ref/forms/validation/ "Django 6.1: Form and field validation"
[4]: https://faker.readthedocs.io/en/master/fakerclass.html "Faker: Using the Faker Class"
