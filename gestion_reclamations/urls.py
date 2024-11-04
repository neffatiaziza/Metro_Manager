from django.urls import path
from . import views
from .views import ReclamationUpdateView

urlpatterns = [
    path('deposer/', views.deposer_reclamation, name='reclamations_deposer'),
    path('mes_reclamations/', views.consulter_mes_reclamations, name='reclamations_mes_reclamations'),
    path('toutes_reclamations/', views.consulter_toutes_reclamations, name='reclamations_toutes_reclamations'),
    path('reclamation/<int:reclamation_id>/delete/', views.delete_reclamation, name='delete_reclamation'),
    path('reclamations/<int:pk>/edit/', ReclamationUpdateView.as_view(), name='reclamation-edit'),
]