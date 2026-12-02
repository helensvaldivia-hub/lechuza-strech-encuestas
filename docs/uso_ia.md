# Registro de uso de inteligencia artificial

## Propósito

La inteligencia artificial se utilizó como herramienta de apoyo al desarrollo, no como sustituto de la revisión técnica. Su función fue ayudar a convertir la rúbrica en evidencias implementables, proponer mejoras de interfaz, sugerir casos de prueba y generar un conjunto inicial de preguntas y alternativas.

## Prompt de análisis de requisitos

> «Analiza una rúbrica de Django que evalúa variables y operaciones, estructuras, paquetes externos, aplicación funcional, MVC, configuración, Models, vistas, templates, tecnologías del lado del servidor, uso de IA, datos de prueba y relación con hosting y dominios. Propón una matriz de evidencias concretas para alcanzar el nivel destacado.»

### Resultado adoptado y adaptación

La propuesta se transformó en una matriz de doce indicadores y se vinculó cada indicador a archivos concretos. Para reforzar el indicador 10 se incorporó una función real de asistencia editorial con OpenAI, sin convertir la IA en una dependencia del flujo de votación.

## Prompt de diseño de interfaz

> «Propón una interfaz web clara, artesanal y responsiva para Lechuza Strech, una comunidad de mostacillas, tejidos, punch needle, punto cruz, pintura, cuentos, cultura, género y anime. Debe usar colores suaves, categorías visibles y una presentación que transmita creatividad sin perder legibilidad.»

### Resultado adoptado y adaptación

Se adoptó una identidad visual con tonos verdes, tarjetas de encuesta, tipografía jerarquizada, botones de acción, estados vacíos y barras de progreso. La propuesta se implementó mediante un template base y un archivo CSS propio. Se ajustaron textos, tamaños y distribución para que el flujo principal fuera comprensible en español y usable en pantallas pequeñas.

## Prompt de datos de prueba

> «Genera preguntas de encuesta en español con cuatro alternativas variadas sobre mostacillas, tejidos, punch needle, punto cruz, pintura, cuentos, cultura, género y anime. Asigna votos no uniformes para probar conteos y porcentajes, usa lenguaje respetuoso y evita contenido sensible o ambiguo.»

### Resultado adoptado y adaptación

Las ideas generadas se revisaron manualmente para eliminar preguntas poco claras, mantener un enfoque inclusivo y asegurar que cada encuesta tuviera alternativas distinguibles. El conjunto final está en `polls/fixtures/encuestas_demo.json`. Además, el comando `seed_polls` permite crear un conjunto más amplio usando `Faker`, una semilla configurable y votos deterministas.

## Verificación de las recomendaciones

Cada recomendación se sometió a controles técnicos antes de conservarse. Las migraciones se generaron con `makemigrations` y se aplicaron con `migrate`; `manage.py check` terminó sin errores; las 20 pruebas automatizadas pasaron; `collectstatic` copió los recursos a `staticfiles`; y las rutas principales se revisaron visualmente en el navegador local.

La validación de entradas se implementó en `QuestionForm`, `ChoiceForm` y `ChoiceVoteForm`. La vista de votación verifica que la alternativa pertenezca a la pregunta solicitada y utiliza transacción atómica con bloqueo de fila. Esta decisión fue adoptada después de comparar la sugerencia de IA con el comportamiento real de Django y con los requisitos de seguridad del flujo.

## Integración real en la aplicación

La vista de detalle incorpora el botón **«Generar sugerencia con OpenAI»**. Al pulsarlo, Django envía al backend la pregunta y su categoría; el backend construye el prompt y llama a la Responses API mediante el SDK oficial. La respuesta se solicita con un esquema estructurado `SurveySuggestion`, se valida con Pydantic y solo después se presenta en la plantilla. Si falta la clave, hay un error de red o el proveedor devuelve una respuesta inválida, el sistema muestra un mensaje comprensible y conserva la encuesta funcionando.

La API se configura con `OPENAI_API_KEY`, `OPENAI_MODEL` y `OPENAI_TIMEOUT` en `.env`. La clave no se incluye en el repositorio, no se envía al navegador y no debe copiarse en el chat. La prueba automatizada simula el proveedor para validar el contrato sin consumir solicitudes; la prueba manual real consiste en configurar una clave propia y pulsar el botón en una encuesta.

## Limitaciones declaradas

La respuesta de OpenAI es una sugerencia editorial y debe revisarse antes de convertirla en una encuesta publicada. El sistema no copia automáticamente la sugerencia al modelo ni la presenta como verdad; la persona usuaria decide si la acepta. La disponibilidad y el costo de la API dependen de la cuenta y del modelo configurado.

## Referencias

[1]: https://docs.djangoproject.com/en/6.1/ref/forms/validation/ "Django 6.1: Form and field validation"
[2]: https://faker.readthedocs.io/en/master/fakerclass.html "Faker: Using the Faker Class"

[3]: https://developers.openai.com/api/docs/quickstart "OpenAI API: Quickstart"
[4]: https://developers.openai.com/api/docs/guides/structured-outputs "OpenAI API: Structured Outputs"
[5]: https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety "OpenAI: Best practices for API key safety"
