# Evaluación inicial frente a la rúbrica

## Diagnóstico

El archivo entregado corresponde a un proyecto Django basado en el tutorial de encuestas (`polls`). La aplicación incluye modelos `Question` y `Choice`, vistas genéricas, una vista para registrar votos, rutas, plantillas básicas, migraciones y una base de datos SQLite. El proyecto pasa la comprobación básica de Django y su única prueba existente.

| N.º | Indicador de la rúbrica | Evidencia inicial encontrada | Nivel estimado inicial | Mejora necesaria para nivel 4 |
|---:|---|---|:---:|---|
| 1 | Identifica variables y operaciones | Existen variables, consultas ORM, contadores y operaciones con `F`, pero no hay explicación ni justificación. | 3 | Documentar variables y operaciones en el código y memoria técnica, usando nombres claros y decisiones justificadas. |
| 2 | Codifica instrucciones, estructuras y operadores | Hay clases, condicionales, bucles, `try/except`, consultas y redirecciones. | 3 | Ordenar la lógica, validar entradas, controlar métodos HTTP y ampliar pruebas. |
| 3 | Utiliza paquetes externos | No se encontró `requirements.txt` ni paquetes externos declarados. | 1 | Incorporar `Faker` para datos de prueba y `WhiteNoise`/`Gunicorn` para servir y desplegar la aplicación, justificando su elección. |
| 4 | Implementa una aplicación sencilla en Django | La encuesta básica funciona, pero la interfaz y el flujo son mínimos. | 3 | Completar flujo de creación, votación, resultados, búsqueda, mensajes y manejo de estados. |
| 5 | Aplica MVC | La separación Django modelo-vista-template existe implícitamente. | 3 | Explicar la correspondencia MVC y mantener responsabilidades separadas mediante formularios y vistas. |
| 6 | Configura el entorno Django | La configuración funciona en el entorno original, pero no es reproducible porque faltan dependencias y pasos. | 2 | Agregar `requirements.txt`, `.env.example`, instrucciones de instalación, migración, datos y ejecución. |
| 7 | Implementa Django Models | Existen dos modelos y una relación foránea. | 3 | Añadir validaciones, metadatos, relaciones explícitas, índices y administración útil. |
| 8 | Implementa vistas y templates | Hay vistas y tres templates funcionales, pero son muy básicos. | 3 | Crear templates reutilizables, formulario, navegación, estilos, mensajes y estados vacíos/error. |
| 9 | Utiliza tecnologías del lado del servidor | Se utiliza Django ORM, SQLite, vistas basadas en clases y protección CSRF. | 3 | Integrar búsqueda, agregaciones, transacciones, configuración de producción y WSGI. |
| 10 | Utiliza IA como apoyo | No hay registro de prompts, revisión ni adaptación de recomendaciones. | 1 | Incorporar una memoria de uso de IA con prompts, decisiones adoptadas, verificaciones y adaptaciones. |
| 11 | Genera y utiliza datos de prueba con IA | Hay una base SQLite, pero no existe generador, fixture documentado ni validación de cobertura. | 1 | Incluir fixture de datos asistidos por IA, comando con `Faker` y pruebas automatizadas de escenarios representativos. |
| 12 | Relaciona solución con protocolos, hosting y dominios | No hay documentación de despliegue ni relación entre HTTP/HTTPS, WSGI, hosting y DNS. | 1 | Añadir documento técnico de protocolo, servidor WSGI, archivos estáticos, hosting, dominio y alternativas de despliegue. |

## Plan de mejora

La versión mejorada conservará la idea de encuestas, pero la presentará como una aplicación organizada de votaciones. Se incorporarán modelos más expresivos, formularios, validación de votos, búsqueda, resultados con porcentajes, plantillas reutilizables, estilos, datos de prueba, pruebas automatizadas, documentación de IA y guía de despliegue. La meta es que cada indicador tenga una evidencia visible en el código o en la documentación entregada.
