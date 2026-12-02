from unittest.mock import Mock, patch

from django.test import TestCase, override_settings

from .ai import AIConfigurationError, SurveySuggestion, generate_survey_suggestion
from .models import Question


class OpenAIServiceTests(TestCase):
    def setUp(self):
        self.question = Question.objects.create(
            question_text="¿Qué tejido te gustaría aprender?",
            category="tejidos",
            description="Preferencias de la comunidad creativa.",
        )

    @override_settings(OPENAI_API_KEY="")
    def test_ai_requires_api_key(self):
        with self.assertRaises(AIConfigurationError):
            generate_survey_suggestion(self.question)

    @override_settings(OPENAI_API_KEY="test-key", OPENAI_MODEL="gpt-4o-mini")
    @patch("polls.ai.OpenAI")
    def test_ai_parses_structured_response(self, mocked_openai):
        parsed = SurveySuggestion(
            improved_question="¿Qué proyecto tejido te gustaría iniciar?",
            alternatives=["Amigurumi", "Gorro", "Chal"],
            rationale="La pregunta es concreta y presenta opciones equilibradas.",
            inclusive_note="No presupone experiencia ni gustos de una sola persona.",
        )
        fake_response = Mock()
        fake_response.output_parsed = parsed
        mocked_openai.return_value.responses.parse.return_value = fake_response

        result = generate_survey_suggestion(self.question)

        self.assertEqual(result["improved_question"], "¿Qué proyecto tejido te gustaría iniciar?")
        mocked_openai.return_value.responses.parse.assert_called_once()
        self.assertEqual(
            mocked_openai.return_value.responses.parse.call_args.kwargs["model"],
            "gpt-4o-mini",
        )
        self.assertEqual(
            mocked_openai.return_value.responses.parse.call_args.kwargs["text_format"],
            SurveySuggestion,
        )
