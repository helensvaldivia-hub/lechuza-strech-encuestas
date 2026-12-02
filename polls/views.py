from django.contrib import messages
from django.db import transaction
from django.db.models import Count, F, Q, Sum
from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils import timezone
from django.views import generic
from django.views.decorators.http import require_POST

from .ai import AIConfigurationError, AIServiceError, generate_survey_suggestion
from .forms import ChoiceFormSet, ChoiceVoteForm, QuestionForm
from .models import Choice, Question


class IndexView(generic.ListView):
    """Catálogo de encuestas activas y ya publicadas."""

    template_name = "polls/index.html"
    context_object_name = "latest_question_list"
    paginate_by = 6

    def get_queryset(self):
        search_term = self.request.GET.get("q", "").strip()
        category = self.request.GET.get("category", "").strip()
        queryset = (
            Question.objects.filter(is_active=True, pub_date__lte=timezone.now())
            .annotate(vote_total=Sum("choices__votes"), choice_count=Count("choices"))
            .order_by("-pub_date", "question_text")
            .prefetch_related("choices")
        )
        if search_term:
            queryset = queryset.filter(
                Q(question_text__icontains=search_term)
                | Q(description__icontains=search_term)
            )
        if category:
            queryset = queryset.filter(category=category)
        return queryset

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["search_term"] = self.request.GET.get("q", "").strip()
        context["selected_category"] = self.request.GET.get("category", "").strip()
        context["category_choices"] = Question.CATEGORY_CHOICES
        context["total_questions"] = Question.objects.filter(
            is_active=True, pub_date__lte=timezone.now()
        ).count()
        return context


class DetailView(generic.DetailView):
    """Muestra una encuesta y prepara el formulario de votación."""

    model = Question
    template_name = "polls/detail.html"
    context_object_name = "question"

    def get_queryset(self):
        return Question.objects.filter(is_active=True).prefetch_related("choices")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["vote_form"] = ChoiceVoteForm(question=context["question"])
        return context


def create_question(request):
    """Crea una pregunta con entre dos y seis alternativas."""
    question = Question()
    if request.method == "POST":
        form = QuestionForm(request.POST)
        formset = ChoiceFormSet(request.POST, instance=question)
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                question = form.save()
                formset.instance = question
                formset.save()
            messages.success(request, "La encuesta se creó correctamente.")
            return redirect("polls:detail", pk=question.pk)
    else:
        form = QuestionForm(initial={"pub_date": timezone.now()})
        formset = ChoiceFormSet(instance=question)
    return render(
        request,
        "polls/create.html",
        {"form": form, "formset": formset},
    )


class ResultsView(generic.DetailView):
    """Presenta resultados agregados y porcentajes por alternativa."""

    model = Question
    template_name = "polls/results.html"
    context_object_name = "question"

    def get_queryset(self):
        return Question.objects.filter(is_active=True).prefetch_related("choices")

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        question = context["question"]
        choices = list(question.choices.all())
        total_votes = sum(choice.votes for choice in choices)
        for choice in choices:
            choice.percentage = f"{((choice.votes / total_votes) * 100) if total_votes else 0:.1f}"
        context["choices_with_percentages"] = choices
        context["total_votes"] = total_votes
        context["has_votes"] = total_votes > 0
        return context


@require_POST
def ai_assistant(request, question_id):
    """Solicita una sugerencia editorial de OpenAI para una encuesta existente."""
    question = get_object_or_404(
        Question.objects.prefetch_related("choices"),
        pk=question_id,
        is_active=True,
    )
    try:
        ai_result = generate_survey_suggestion(question)
        messages.success(request, "La sugerencia de IA fue generada y validada correctamente.")
    except AIConfigurationError as exc:
        messages.error(request, str(exc))
        ai_result = None
    except AIServiceError as exc:
        messages.error(request, str(exc))
        ai_result = None

    return render(
        request,
        "polls/detail.html",
        {
            "question": question,
            "vote_form": ChoiceVoteForm(question=question),
            "ai_result": ai_result,
        },
    )


@require_POST
def vote(request, question_id):
    """Registra un voto válido y evita duplicar el envío mediante PRG."""
    question = get_object_or_404(
        Question.objects.prefetch_related("choices"),
        pk=question_id,
        is_active=True,
    )
    form = ChoiceVoteForm(request.POST, question=question)
    if not form.is_valid():
        messages.error(request, "Selecciona una alternativa válida para votar.")
        return render(request, "polls/detail.html", {"question": question, "vote_form": form})

    with transaction.atomic():
        selected_choice = Choice.objects.select_for_update().get(
            pk=form.cleaned_data["choice"].pk,
            question=question,
        )
        selected_choice.votes = F("votes") + 1
        selected_choice.save(update_fields=["votes"])

    messages.success(request, "Tu voto fue registrado correctamente.")
    return HttpResponseRedirect(reverse("polls:results", args=(question.id,)))
