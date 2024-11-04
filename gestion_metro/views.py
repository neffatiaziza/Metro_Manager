from django.shortcuts import render


def index_metro(request):
    return render(request, 'gestion_metro/index.html')

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views.generic import ListView, DetailView
from django.urls import reverse_lazy


from .models import Metro



from django.views.generic import ListView
from django.utils import timezone
from .models import Metro

class metroListView(ListView):
    model = Metro
    template_name = 'gestion_metro/index.html'
    context_object_name = 'list'
    
    def get_queryset(self):
        # Obtenir la date d'aujourd'hui
        today = timezone.now().date()
        
        # Filtrer pour obtenir uniquement les métros dont la date est aujourd'hui
        return Metro.objects.filter(day=today)

