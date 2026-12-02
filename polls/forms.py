from django import forms
from django.core.exceptions import ValidationError
from django.forms import inlineformset_factory
from django.forms.models import BaseInlineFormSet

from .models import Choice, Question


class QuestionForm(forms.ModelForm):
    """Formulario de alta de una encuesta."""

    pub_date = forms.DateTimeField(
        label="Fecha de publicación",
        input_formats=["%Y-%m-%dT%H:%M"],
        widget=forms.DateTimeInput(
            format="%Y-%m-%dT%H:%M",
            attrs={"class": "input", "type": "datetime-local"},
        ),
    )

    class Meta:
        model = Question
        fields = ("question_text", "category", "description", "pub_date", "is_active")
        widgets = {
            "question_text": forms.TextInput(
                attrs={"class": "input", "placeholder": "Ej.: ¿Qué técnica creativa te gustaría aprender?"}
            ),
            "category": forms.Select(attrs={"class": "input"}),
            "description": forms.Textarea(
                attrs={"class": "input", "rows": 4, "placeholder": "Cuenta qué inspira esta pregunta para la comunidad."}
            ),
            "is_active": forms.CheckboxInput(attrs={"class": "checkbox"}),
        }
        labels = {
            "question_text": "Pregunta",
            "category": "Tema",
            "description": "Descripción",
            "pub_date": "Fecha de publicación",
            "is_active": "Publicar inmediatamente",
        }

    def clean_question_text(self):
        value = self.cleaned_data["question_text"].strip()
        if len(value) < 10:
            raise forms.ValidationError("La pregunta debe tener al menos 10 caracteres.")
        return value


class ChoiceForm(forms.ModelForm):
    class Meta:
        model = Choice
        fields = ("choice_text",)
        widgets = {
            "choice_text": forms.TextInput(
                attrs={"class": "input", "placeholder": "Escribe una alternativa"}
            )
        }
        labels = {"choice_text": "Alternativa"}

    def clean_choice_text(self):
        value = self.cleaned_data["choice_text"].strip()
        if len(value) < 2:
            raise forms.ValidationError("La alternativa debe tener al menos 2 caracteres.")
        return value


class SpanishChoiceFormSet(BaseInlineFormSet):
    default_error_messages = {
        **BaseInlineFormSet.default_error_messages,
        "too_few_forms": "Debes ingresar al menos %(num)s alternativas.",
        "too_many_forms": "Puedes ingresar como máximo %(num)s alternativas.",
    }

    def clean(self):
        super().clean()
        normalized_values = set()
        has_duplicates = False
        for form in self.forms:
            value = form.cleaned_data.get("choice_text", "").strip().casefold()
            if value and value in normalized_values:
                has_duplicates = True
            if value:
                normalized_values.add(value)
        if has_duplicates:
            raise ValidationError("Las alternativas deben ser diferentes entre sí.")


ChoiceFormSet = inlineformset_factory(
    Question,
    Choice,
    form=ChoiceForm,
    formset=SpanishChoiceFormSet,
    extra=3,
    min_num=2,
    max_num=6,
    validate_min=True,
    validate_max=True,
    can_delete=False,
)


class ChoiceVoteForm(forms.Form):
    """Formulario seguro para votar solo por una alternativa de la pregunta."""

    choice = forms.ModelChoiceField(
        queryset=Choice.objects.none(),
        empty_label=None,
        widget=forms.RadioSelect,
        label="Selecciona una alternativa",
    )

    def __init__(self, *args, question=None, **kwargs):
        super().__init__(*args, **kwargs)
        if question is not None:
            self.fields["choice"].queryset = question.choices.all()
