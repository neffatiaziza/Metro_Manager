from django.urls import path
from . import views
from .views import StationListView

urlpatterns = [
    path("liststations/", StationListView.as_view(), name="afficher_stations"),
]
