from django.urls import path
from . import views
<<<<<<< HEAD
# from .views import ReclamationUpdateView


urlpatterns = [
    # Route pour déposer une réclamation (accessible via POST ou GET)
    path('deposer/', views.deposer_reclamation, name='reclamations_deposer'),
    # autres URL
    # Route pour afficher la liste des réclamations de l'utilisateur connecté
    path('mes_reclamations/', views.consulter_mes_reclamations, name='reclamations_mes_reclamations'),
    
    # Route pour supprimer une réclamation spécifique
    path('reclamation/<int:reclamation_id>/delete/', views.delete_reclamation, name='delete_reclamation'),
    
    # Route pour éditer une réclamation en particulier (en utilisant le paramètre pk)
    # path('reclamations/<int:pk>/edit/', ReclamationUpdateView.as_view(), name='reclamation-edit'),
    path('reclamations/<int:pk>/edit/', views.modifier_reclamation, name='reclamation-edit'),

]
=======
from .views import ReclamationUpdateView

urlpatterns = [
    path('deposer/', views.deposer_reclamation, name='reclamations_deposer'),
    path('mes_reclamations/', views.consulter_mes_reclamations, name='reclamations_mes_reclamations'),
    path('toutes_reclamations/', views.consulter_toutes_reclamations, name='reclamations_toutes_reclamations'),
    path('reclamation/<int:reclamation_id>/delete/', views.delete_reclamation, name='delete_reclamation'),
    path('reclamations/<int:pk>/edit/', ReclamationUpdateView.as_view(), name='reclamation-edit'),
]
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
