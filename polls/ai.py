"""Integración segura con la API de OpenAI para apoyar la creación de encuestas."""

from pydantic import BaseModel, Field
from openai import APIConnectionError, APIError, APITimeoutError, OpenAI, RateLimitError
from django.conf import settings


class SurveySuggestion(BaseModel):
    """Respuesta estructurada que la interfaz puede presentar con seguridad."""

    improved_question: str = Field(min_length=10, max_length=200)
    alternatives: list[str] = Field(min_length=2, max_length=6)
    rationale: str = Field(min_length=20, max_length=500)
    inclusive_note: str = Field(min_length=10, max_length=300)


class AIConfigurationError(RuntimeError):
    """Se lanza cuando el proyecto no tiene una clave OpenAI configurada."""


class AIServiceError(RuntimeError):
    """Se lanza cuando el proveedor no responde o devuelve datos inválidos."""


def generate_survey_suggestion(question):
    """Solicita a OpenAI una mejora temática y devuelve un diccionario validado."""
    api_key = settings.OPENAI_API_KEY
    if not api_key:
        raise AIConfigurationError(
            "Configura OPENAI_API_KEY en el archivo .env antes de usar el asistente."
        )

    client = OpenAI(api_key=api_key, timeout=settings.OPENAI_TIMEOUT)
    prompt = f"""
Analiza esta encuesta de una comunidad creativa llamada Lechuza Strech.
Tema actual: {question.get_category_display()}
Pregunta actual: {question.question_text}
Descripción: {question.description or 'Sin descripción'}

Propón una versión más clara y atractiva, entre 2 y 6 alternativas equilibradas,
y una explicación breve. Puedes relacionarla con mostacillas, tejidos, punch needle,
punto cruz, pintura, cuentos, cultura, género o anime, pero no inventes datos
personales ni uses marcas o personajes protegidos como si fueran propios.
Usa lenguaje inclusivo, respetuoso y fácil de entender. Devuelve únicamente el
objeto estructurado solicitado.
""".strip()

    try:
        response = client.responses.parse(
            model=settings.OPENAI_MODEL,
            input=[
                {
                    "role": "system",
                    "content": "Eres una asesora editorial para una comunidad de arte y manualidades.",
                },
                {"role": "user", "content": prompt},
            ],
            text_format=SurveySuggestion,
        )
    except (APIConnectionError, APITimeoutError, RateLimitError, APIError) as exc:
        raise AIServiceError(
            "No fue posible consultar OpenAI. Revisa la conexión, el modelo y los límites de la cuenta."
        ) from exc

    parsed = response.output_parsed
    if parsed is None:
        raise AIServiceError("OpenAI no devolvió una respuesta estructurada válida.")
    return parsed.model_dump()
