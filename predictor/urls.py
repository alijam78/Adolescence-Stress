
from django.urls import path
from . import views
urlpatterns = [
    path("", views.index, name="index"),
    path("questionnaire/", views.questionnaire, name="questionnaire"),
    path("result/", views.result, name="result"),
    path("history/", views.history, name="history"),
]
