from django.urls import path
from . import views
from .views import deposer_conge
from .views import consulter_mes_conges


urlpatterns = [
    path("deposer/", views.deposer_conge, name="ajouter_deposer"),
    path("mes_conges/", consulter_mes_conges, name="conges_mes_conges"),
    # URL for viewing user’s leaves
    path(
        "conge/<int:conge_id>/pdf/",
        views.generer_attestation_pdf,
        name="generer_attestation_pdf",
    ),
]
