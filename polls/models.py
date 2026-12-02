from datetime import timedelta

from django.db import models
from django.utils import timezone


class Question(models.Model):
    """Pregunta publicada en el catálogo de encuestas."""

    CATEGORY_CHOICES = [
        ("mostacillas", "Mostacillas"),
        ("tejidos", "Tejidos"),
        ("punch_needle", "Punch needle"),
        ("punto_cruz", "Punto cruz"),
        ("pintura", "Pintura"),
        ("cuentos", "Cuentos"),
        ("cultura", "Cultura"),
        ("genero", "Género"),
        ("anime", "Anime"),
    ]

    question_text = models.CharField("pregunta", max_length=200)
    category = models.CharField(
        "categoría", max_length=20, choices=CATEGORY_CHOICES, default="tejidos"
    )
    description = models.TextField("descripción", blank=True)
    pub_date = models.DateTimeField("fecha de publicación", default=timezone.now)
    is_active = models.BooleanField("activa", default=True)
    created_at = models.DateTimeField("creada", default=timezone.now, editable=False)
    updated_at = models.DateTimeField("actualizada", default=timezone.now, editable=False)

    class Meta:
        ordering = ["-pub_date", "question_text"]
        indexes = [
            models.Index(fields=["is_active", "-pub_date"]),
            models.Index(fields=["question_text"]),
        ]
        verbose_name = "pregunta"
        verbose_name_plural = "preguntas"

    def __str__(self):
        return self.question_text

    def save(self, *args, **kwargs):
        self.updated_at = timezone.now()
        super().save(*args, **kwargs)

    def was_published_recently(self):
        """Indica si la pregunta fue publicada durante las últimas 24 horas."""
        now = timezone.now()
        return now - timedelta(days=1) <= self.pub_date <= now

    @property
    def total_votes(self):
        """Suma de votos; útil cuando la instancia no viene anotada por una consulta."""
        return sum(choice.votes for choice in self.choices.all())


class Choice(models.Model):
    """Alternativa de respuesta perteneciente a una pregunta."""

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="choices",
        verbose_name="pregunta",
    )
    choice_text = models.CharField("alternativa", max_length=200)
    votes = models.PositiveIntegerField("votos", default=0)

    class Meta:
        ordering = ["choice_text"]
        constraints = [
            models.UniqueConstraint(
                fields=["question", "choice_text"],
                name="unique_choice_per_question",
            ),
        ]
        verbose_name = "alternativa"
        verbose_name_plural = "alternativas"

    def __str__(self):
        return self.choice_text
