from django.contrib import admin

from .models import Choice, Question


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 0
    min_num = 2
    max_num = 6


@admin.register(Question)
class QuestionAdmin(admin.ModelAdmin):
    list_display = ("question_text", "category", "pub_date", "is_active", "total_votes_display")
    list_filter = ("category", "is_active", "pub_date")
    search_fields = ("question_text", "description")
    date_hierarchy = "pub_date"
    inlines = (ChoiceInline,)

    @admin.display(description="Votos totales")
    def total_votes_display(self, obj):
        return obj.total_votes


@admin.register(Choice)
class ChoiceAdmin(admin.ModelAdmin):
    list_display = ("choice_text", "question", "votes")
    list_filter = ("question",)
    search_fields = ("choice_text", "question__question_text")


admin.site.site_header = "Lechuza Strech | Administración"
admin.site.site_title = "Lechuza Strech"
admin.site.index_title = "Gestión de preguntas creativas"
