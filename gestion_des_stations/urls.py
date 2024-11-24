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
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
