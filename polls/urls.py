from django.urls import path

from . import views

app_name = "polls"

urlpatterns = [
    path("", views.IndexView.as_view(), name="index"),
    path("crear/", views.create_question, name="create"),
    path("<int:pk>/", views.DetailView.as_view(), name="detail"),
    path("<int:pk>/resultados/", views.ResultsView.as_view(), name="results"),
    path("<int:question_id>/asistente-ia/", views.ai_assistant, name="ai_assistant"),
    path("<int:question_id>/votar/", views.vote, name="vote"),
]
