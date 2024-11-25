from django.urls import path
from . import views

urlpatterns = [
    path("list", views.TrajetListView.as_view(), name='liste_trajets'),
    path("<int:id>/", views.TrajetDetailView.as_view(), name='detail_trajet'),
    path("", views.index, name="index"),
]
