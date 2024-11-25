from django.urls import path
from . import views
from django.conf.urls.static import static
from .views import get_clients_per_day_chart
from django.conf import settings

app_name = "client"
urlpatterns = [
    path("", views.accueil, name="accueil"),
    path("ajouter/", views.ajouter_client, name="ajouter_client"),
    path("clients/chart/", views.get_clients_per_day_chart, name="clients-chart"),
    path("connecter/", views.connecter, name="connecter"),
    path("ticket/", views.ticket, name="ticket"),  # Ajoute cette ligne
    path("generate_pdf/", views.generate_pdf, name="generate_pdf"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
