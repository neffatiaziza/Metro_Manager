from django.urls import path
from . import views

urlpatterns = [
    path("list", views.TrajetListView.as_view(), name='liste_trajets'),
    path("<int:trajet_id>/", views.trajet_detail, name='detail_trajet'),
    path("stats/", views.trajet_statistics, name='stats_trajets'),
]
