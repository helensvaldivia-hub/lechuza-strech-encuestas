# Referencias oficiales consultadas

- Quickstart de OpenAI: https://developers.openai.com/api/docs/quickstart
  - El SDK oficial de Python usa `from openai import OpenAI`, `OpenAI()` y `client.responses.create(...)` o métodos relacionados de Responses API.
  - La clave puede cargarse desde la variable de entorno `OPENAI_API_KEY`.

- Seguridad de claves: https://help.openai.com/en/articles/5112595-best-practices-for-api-key-safety
  - La clave no debe exponerse en navegadores ni aplicaciones cliente.
  - Las solicitudes deben pasar por el backend propio.
  - No se debe confirmar la clave en el repositorio; se recomienda usar variables de entorno.

- Structured Outputs: https://developers.openai.com/api/docs/guides/structured-outputs
  - Las respuestas estructuradas permiten solicitar que la salida siga un JSON Schema.
  - El SDK de Python permite usar modelos Pydantic con `client.responses.parse(...)` y `text_format`.
  - La respuesta parsed puede validarse antes de presentarla en la interfaz.
