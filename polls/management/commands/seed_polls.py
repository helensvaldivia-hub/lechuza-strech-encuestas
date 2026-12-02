from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone
from faker import Faker

from polls.models import Choice, Question


class Command(BaseCommand):
    help = "Genera encuestas temáticas y votos de prueba reproducibles para Lechuza Strech."

    def add_arguments(self, parser):
        parser.add_argument(
            "--count",
            type=int,
            default=9,
            help="Cantidad de encuestas a crear (entre 1 y 10).",
        )
        parser.add_argument(
            "--reset",
            action="store_true",
            help="Elimina las encuestas existentes antes de generar datos.",
        )
        parser.add_argument(
            "--seed",
            type=int,
            default=2026,
            help="Semilla para repetir el mismo conjunto de datos.",
        )

    def handle(self, *args, **options):
        count = max(1, min(options["count"], 10))
        fake = Faker("es_ES")
        Faker.seed(options["seed"])

        if options["reset"]:
            Question.objects.all().delete()

        question_bank = [
            (
                "¿Qué pieza te gustaría crear con mostacillas?",
                "Una pregunta para compartir ideas sobre accesorios y detalles hechos a mano.",
                "mostacillas",
                ["Pulsera", "Collar", "Llavero", "Decoración para el hogar"],
            ),
            (
                "¿Qué proyecto de tejido te gustaría comenzar?",
                "Exploramos los proyectos que más motivan a la comunidad de hilos y lanas.",
                "tejidos",
                ["Amigurumi", "Gorro", "Chal", "Manta"],
            ),
            (
                "¿Qué diseño elegirías para un proyecto de punch needle?",
                "Una invitación a elegir formas, colores y temas para bordar con textura.",
                "punch_needle",
                ["Flores", "Animales", "Formas geométricas", "Una frase inspiradora"],
            ),
            (
                "¿Qué motivo te gustaría bordar en punto cruz?",
                "La comunidad puede decidir entre motivos decorativos, culturales y originales.",
                "punto_cruz",
                ["Naturaleza", "Personaje original", "Patrón geométrico", "Frase o palabra"],
            ),
            (
                "¿Qué tipo de pintura te gustaría practicar?",
                "Una encuesta para descubrir nuevas rutas de experimentación artística.",
                "pintura",
                ["Acuarela", "Acrílico", "Gouache", "Técnica mixta"],
            ),
            (
                "¿Qué historia te gustaría leer o crear?",
                "Las historias también son una forma de cuidar la memoria y compartir imaginación.",
                "cuentos",
                ["Fantasía", "Vida cotidiana", "Relato tradicional", "Aventura"],
            ),
            (
                "¿Qué expresión cultural te gustaría conocer mejor?",
                "Abrimos espacio para conversar sobre saberes, oficios y memorias de distintas comunidades.",
                "cultura",
                ["Artesanía local", "Música y danza", "Relatos orales", "Celebraciones y tradiciones"],
            ),
            (
                "¿Qué tema sobre género te gustaría conversar en la comunidad?",
                "Una pregunta respetuosa para compartir miradas sobre participación, identidad y representación.",
                "genero",
                ["Representación en el arte", "Igualdad de oportunidades", "Identidades y expresiones", "Cuidados y comunidad"],
            ),
            (
                "¿Qué género de anime prefieres para inspirarte?",
                "Conversemos sobre historias, estilos y personajes que despiertan creatividad.",
                "anime",
                ["Fantasía", "Aventura", "Romance y vida cotidiana", "Ciencia ficción"],
            ),
        ]

        created_questions = 0
        created_choices = 0
        for index in range(count):
            text, description, category, alternatives = question_bank[index % len(question_bank)]
            if index >= len(question_bank):
                text = f"{text} ({fake.unique.word().capitalize()})"
            question, _ = Question.objects.update_or_create(
                question_text=text,
                defaults={
                    "description": description,
                    "category": category,
                    "pub_date": timezone.now() - timedelta(hours=index * 4),
                    "is_active": True,
                },
            )
            question.choices.all().delete()
            for choice_index, alternative in enumerate(alternatives):
                Choice.objects.create(
                    question=question,
                    choice_text=alternative,
                    votes=(index * 7 + choice_index * 3) % 22,
                )
                created_choices += 1
            created_questions += 1

        self.stdout.write(
            self.style.SUCCESS(
                f"Datos listos para Lechuza Strech: {created_questions} encuestas y {created_choices} alternativas."
            )
        )
