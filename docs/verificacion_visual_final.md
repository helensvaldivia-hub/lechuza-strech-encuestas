# Verificación visual final

La ruta `/polls/crear/` muestra la etiqueta corregida «Fecha de publicación», cinco campos visibles de alternativas, ayuda «2–6 opciones» y navegación consistente.

La ruta `/polls/2/resultados/` muestra 18 votos registrados, porcentajes con punto decimal (16.7 %, 50.0 %, 33.3 % y 0.0 %), barras de progreso proporcionales y el botón para volver a votar. La presentación mantiene el panel informativo lateral, el encabezado y el pie de página.

## Revisión personalizada de Lechuza Strech

La portada final se verificó en `http://127.0.0.1:8000/polls/`. El título del navegador es «Explorar | Lechuza Strech», la marca visible muestra «Lechuza Strech» y el hero presenta el mensaje «Ideas que se tejen y se comparten». El catálogo muestra 9 encuestas activas con etiquetas de Mostacillas, Tejidos, Punch needle, Punto cruz, Pintura y Cuentos en la primera página, además de filtro por categoría y paginación. La paleta visual combina verde, crema y lavanda, y el diseño se renderiza correctamente en la vista de escritorio.

La URL pública de Instagram proporcionada fue revisada, pero Instagram redirigió al inicio de sesión; por ello se utilizó como identidad el nombre y usuario suministrados por la usuaria, sin extraer contenido privado.

## Revisión del detalle y asistencia IA

La ruta `http://127.0.0.1:8000/polls/102/` se verificó con la encuesta de Mostacillas. El título es «Mostacillas | Lechuza Strech», la categoría aparece como etiqueta, las cuatro alternativas se muestran correctamente y la tarjeta «Mejorar esta idea con IA» incluye el botón «Generar sugerencia con OpenAI». La acción es un formulario POST protegido con CSRF. La prueba local sin una clave configurada conserva la página y permite mostrar el mensaje de configuración pendiente; con una clave válida, la misma acción consulta OpenAI y renderiza la respuesta estructurada.
