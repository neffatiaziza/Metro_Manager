
from django.shortcuts import render
from .models import Trajet
from django.views.generic import ListView
from django.views.generic import DetailView


class TrajetListView(ListView):
    model = Trajet
    template_name = "gestion_trajets/list_trajets.html"
    context_object_name = "trajets"

class TrajetDetailView(DetailView):
    model = Trajet
    template_name = "gestion_trajets/detail_trajet.html"
    context_object_name = "trajet"

    def get_object(self):
        trajet_id = self.kwargs.get("id")
        return Trajet.objects.get(id=trajet_id)
    model = Trajet
    template_name = "gestion_trajets/detail_trajet.html"
    context_object_name = "trajet"


def index(request):
    return render(request, "gestion_trajets/index.html")


