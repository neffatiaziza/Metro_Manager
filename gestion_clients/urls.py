<<<<<<< HEAD
from django.urls import path
from . import views

app_name = 'client'
urlpatterns = [
    path('acc/', views.accueil, name='accueil'),
    path('ajouter/', views.ajouter_client, name='ajouter_client')
=======
from django.urls import path
from . import views

app_name = 'client'
urlpatterns = [
    path('acc/', views.accueil, name='accueil'),
    path('ajouter/', views.ajouter_client, name='ajouter_client')
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
]