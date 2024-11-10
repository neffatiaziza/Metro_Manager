<<<<<<< HEAD
from django.urls import path
from . import views
from .views import StationListView

urlpatterns = [
    path('liststations/', StationListView.as_view(), name='afficher_stations'),
]
=======
from django.urls import path
from . import views
from .views import StationListView

urlpatterns = [
    path('liststations/', StationListView.as_view(), name='afficher_stations'),
]
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
