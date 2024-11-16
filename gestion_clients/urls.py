from django.urls import path
from . import views

app_name = "client"
urlpatterns = [
    path("", views.accueil, name="accueil"),
    path("ajouter/", views.ajouter_client, name="ajouter_client"),
]
