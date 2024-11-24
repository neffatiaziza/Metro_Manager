from django.shortcuts import render


def index_metro(request):
    return render(request, 'gestion_metro/index.html')

from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import render
from django.views.generic import ListView, DetailView
from django.urls import reverse_lazy


from .models import Metro
<<<<<<< HEAD
from django.shortcuts import render
import matplotlib.pyplot as plt
from io import BytesIO
import base64
=======
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3



from django.views.generic import ListView
from django.utils import timezone
from .models import Metro

<<<<<<< HEAD
from django.utils import timezone
from django.shortcuts import render
from django.views.generic import ListView
from .models import Metro

from django.shortcuts import render
from django.utils import timezone
from django.views.generic import ListView
from .models import Metro

class metroListView(ListView):
    model = Metro
    template_name = 'gestion_metro/index.html'
    context_object_name = 'list'  # This will hold the list of all metros
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        # Get today's date
        today = timezone.now().date()
        
        # List of all metros
        all_metros = Metro.objects.all()
        
        # List of metros with today's date
        todays_metros = Metro.objects.filter(day=today)
        
        # Add both lists to the context
        context['list'] = all_metros
        context['list1'] = todays_metros
        
        # Handle search query
        search_query = self.request.GET.get('search', '')  # Get the search term from the query string
        
        if search_query:
            # Filter metros by the number provided in the search input
            all_metros = all_metros.filter(numero_metro__icontains=search_query)
            context['list'] = all_metros  # Update the list with the filtered metros
        
        context['search_query'] = search_query  # Add search query to context for pre-filling the search field
        
        return context



# views.py
from django.shortcuts import render, redirect, get_object_or_404
from .models import Metro, Rating
from .forms import RatingForm

from django.shortcuts import render, get_object_or_404, redirect
from .models import Metro, Rating
from .forms import RatingForm

def rate_metro(request, metro_id):
    metro = get_object_or_404(Metro, id=metro_id)
    if request.method == 'POST':
        form = RatingForm(request.POST)
        if form.is_valid():
            rating = form.save(commit=False)
            rating.metro = metro
            rating.user = request.user
            rating.save()
            return redirect('metro_detail', metro_id=metro_id)
    else:
        form = RatingForm()
    return render(request, 'gestion_metro/rate_metro.html', {'form': form, 'metro': metro})


# views.py
def metro_detail(request, metro_id):
    metro = get_object_or_404(Metro, id=metro_id)
    ratings = metro.ratings.all()  # Obtenez toutes les évaluations pour ce métro
    return render(request, 'gestion_metro/metro_detail.html', {'metro': metro, 'ratings': ratings})



def jeuserpent_view(request):
    return render(request, 'gestion_metro/jeuserpent.html')

def serpentgame_view(request):
    return render(request, 'gestion_metro/cerclegame.html')

def adventure_game_view(request):
    return render(request, 'gestion_metro/adventureGame.html')

def games_view(request):
    return render(request, 'gestion_metro/jeux.html')

def cartes_view(request):
    return render(request, 'gestion_metro/jeuxcartes.html')





from django.db.models import Count  # Import de l'annotation Count

def metro_statistics(request):
    stats = Metro.objects.values('etat').annotate(count=Count('etat'))  # Correction de Count
    data = {item['etat']: item['count'] for item in stats}

    return render(request, 'admin/metro_statistics.html', {'data': data})
=======
class metroListView(ListView):
    model = Metro
    template_name = 'gestion_metro/index.html'
    context_object_name = 'list'
    
    def get_queryset(self):
        # Obtenir la date d'aujourd'hui
        today = timezone.now().date()
        
        # Filtrer pour obtenir uniquement les métros dont la date est aujourd'hui
        return Metro.objects.filter(day=today)

>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
