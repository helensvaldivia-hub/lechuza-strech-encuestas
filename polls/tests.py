from datetime import timedelta
from unittest.mock import patch

from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Choice, Question


class QuestionModelTests(TestCase):
    def test_was_published_recently_with_future_question(self):
        future_question = Question(pub_date=timezone.now() + timedelta(days=30))
        self.assertIs(future_question.was_published_recently(), False)

    def test_was_published_recently_with_recent_question(self):
        recent_question = Question(pub_date=timezone.now() - timedelta(hours=2))
        self.assertIs(recent_question.was_published_recently(), True)

    def test_total_votes_sums_related_choices(self):
        question = Question.objects.create(question_text="Pregunta de prueba")
        Choice.objects.create(question=question, choice_text="Sí", votes=3)
        Choice.objects.create(question=question, choice_text="No", votes=2)
        self.assertEqual(question.total_votes, 5)


class PollViewsTests(TestCase):
    def setUp(self):
        self.question = Question.objects.create(
            question_text="¿Qué opción prefieres?",
            category="tejidos",
            description="Pregunta para validar el flujo completo.",
            pub_date=timezone.now(),
        )
        self.choices = [
            Choice.objects.create(question=self.question, choice_text="Primera opción"),
            Choice.objects.create(question=self.question, choice_text="Segunda opción"),
            Choice.objects.create(question=self.question, choice_text="Tercera opción"),
        ]

    def test_index_lists_published_questions(self):
        response = self.client.get(reverse("polls:index"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, self.question.question_text)
        self.assertContains(response, "Preguntas de la comunidad")
        self.assertContains(response, "Tejidos")

    def test_index_search_filters_questions(self):
        other = Question.objects.create(
            question_text="Encuesta sobre transporte", pub_date=timezone.now()
        )
        Choice.objects.create(question=other, choice_text="Bus")
        Choice.objects.create(question=other, choice_text="Metro")
        response = self.client.get(reverse("polls:index"), {"q": "transporte"})
        self.assertContains(response, other.question_text)
        self.assertNotContains(response, self.question.question_text)

    def test_index_category_filters_questions(self):
        other = Question.objects.create(
            question_text="¿Qué diseño de anime te inspira?",
            category="anime",
            pub_date=timezone.now(),
        )
        Choice.objects.create(question=other, choice_text="Fantasía")
        response = self.client.get(reverse("polls:index"), {"category": "anime"})
        self.assertContains(response, other.question_text)
        self.assertNotContains(response, self.question.question_text)

    def test_detail_displays_choices_and_ai_action(self):
        response = self.client.get(reverse("polls:detail", args=[self.question.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Primera opción")
        self.assertContains(response, "Generar sugerencia con OpenAI")
        self.assertContains(response, "Tejidos")

    def test_vote_requires_post(self):
        response = self.client.get(reverse("polls:vote", args=[self.question.pk]))
        self.assertEqual(response.status_code, 405)

    def test_ai_requires_post(self):
        response = self.client.get(reverse("polls:ai_assistant", args=[self.question.pk]))
        self.assertEqual(response.status_code, 405)

    @patch("polls.views.generate_survey_suggestion")
    def test_ai_success_renders_structured_suggestion(self, mocked_suggestion):
        mocked_suggestion.return_value = {
            "improved_question": "¿Qué proyecto tejido te gustaría iniciar este mes?",
            "alternatives": ["Amigurumi", "Gorro", "Chal"],
            "rationale": "La pregunta es concreta y ofrece opciones equilibradas para la comunidad.",
            "inclusive_note": "Invita a participar sin asumir experiencia previa ni gustos específicos.",
        }
        response = self.client.post(reverse("polls:ai_assistant", args=[self.question.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "¿Qué proyecto tejido te gustaría iniciar este mes?")
        self.assertContains(response, "La sugerencia de IA fue generada")
        mocked_suggestion.assert_called_once_with(response.context["question"])

    @patch("polls.views.generate_survey_suggestion")
    def test_ai_configuration_error_is_explained(self, mocked_suggestion):
        from .ai import AIConfigurationError

        mocked_suggestion.side_effect = AIConfigurationError("Configura OPENAI_API_KEY")
        response = self.client.post(reverse("polls:ai_assistant", args=[self.question.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Configura OPENAI_API_KEY")

    def test_vote_without_choice_returns_validation_error(self):
        response = self.client.post(reverse("polls:vote", args=[self.question.pk]), {})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Selecciona una alternativa válida")
        self.choices[0].refresh_from_db()
        self.assertEqual(self.choices[0].votes, 0)

    def test_valid_vote_increments_choice_and_redirects(self):
        response = self.client.post(
            reverse("polls:vote", args=[self.question.pk]),
            {"choice": self.choices[0].pk},
        )
        self.assertRedirects(response, reverse("polls:results", args=[self.question.pk]))
        self.choices[0].refresh_from_db()
        self.assertEqual(self.choices[0].votes, 1)

    def test_cannot_vote_for_choice_from_another_question(self):
        other = Question.objects.create(question_text="Otra pregunta", pub_date=timezone.now())
        other_choice = Choice.objects.create(question=other, choice_text="Respuesta externa")
        response = self.client.post(
            reverse("polls:vote", args=[self.question.pk]),
            {"choice": other_choice.pk},
        )
        self.assertEqual(response.status_code, 200)
        other_choice.refresh_from_db()
        self.assertEqual(other_choice.votes, 0)

    def test_results_calculate_percentages(self):
        self.choices[0].votes = 3
        self.choices[0].save()
        self.choices[1].votes = 1
        self.choices[1].save()
        response = self.client.get(reverse("polls:results", args=[self.question.pk]))
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context["total_votes"], 4)
        self.assertContains(response, "75.0%")
        self.assertContains(response, "25.0%")

    def test_create_question_requires_two_choices(self):
        response = self.client.post(
            reverse("polls:create"),
            {
                "question_text": "¿Pregunta con una alternativa?",
                "category": "tejidos",
                "description": "No debería guardarse.",
                "pub_date": timezone.now().strftime("%Y-%m-%dT%H:%M"),
                "is_active": "on",
                "choices-TOTAL_FORMS": "3",
                "choices-INITIAL_FORMS": "0",
                "choices-MIN_NUM_FORMS": "2",
                "choices-MAX_NUM_FORMS": "6",
                "choices-0-choice_text": "Solo una",
                "choices-1-choice_text": "",
                "choices-2-choice_text": "",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "al menos 2")
        self.assertFalse(Question.objects.filter(question_text="¿Pregunta con una alternativa?").exists())

    def test_create_question_rejects_duplicate_choices(self):
        response = self.client.post(
            reverse("polls:create"),
            {
                "question_text": "¿Qué técnica creativa prefieres?",
                "category": "pintura",
                "description": "No debería guardar alternativas repetidas.",
                "pub_date": timezone.now().strftime("%Y-%m-%dT%H:%M"),
                "is_active": "on",
                "choices-TOTAL_FORMS": "3",
                "choices-INITIAL_FORMS": "0",
                "choices-MIN_NUM_FORMS": "2",
                "choices-MAX_NUM_FORMS": "6",
                "choices-0-choice_text": "Acuarela",
                "choices-1-choice_text": "Acuarela",
                "choices-2-choice_text": "Acrílico",
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "duplicado")
        self.assertFalse(Question.objects.filter(question_text="¿Qué técnica creativa prefieres?").exists())

    def test_create_question_saves_question_and_choices(self):
        response = self.client.post(
            reverse("polls:create"),
            {
                "question_text": "¿Qué técnica creativa prefieres?",
                "category": "pintura",
                "description": "Elige una técnica artística.",
                "pub_date": timezone.now().strftime("%Y-%m-%dT%H:%M"),
                "is_active": "on",
                "choices-TOTAL_FORMS": "3",
                "choices-INITIAL_FORMS": "0",
                "choices-MIN_NUM_FORMS": "2",
                "choices-MAX_NUM_FORMS": "6",
                "choices-0-choice_text": "Acuarela",
                "choices-1-choice_text": "Acrílico",
                "choices-2-choice_text": "Gouache",
            },
        )
        created = Question.objects.get(question_text="¿Qué técnica creativa prefieres?")
        self.assertRedirects(response, reverse("polls:detail", args=[created.pk]))
        self.assertEqual(created.category, "pintura")
        self.assertEqual(created.choices.count(), 3)
