<<<<<<< HEAD
from django.urls import path
from . import views

app_name = 'client'
urlpatterns = [
    path('', views.accueil, name='accueil'),
    path('ajouter/', views.ajouter_client, name='ajouter_client')
=======
from django.urls import path
from . import views

urlpatterns = [
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
]