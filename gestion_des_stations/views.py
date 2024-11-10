<<<<<<< HEAD
from django.shortcuts import render
from .models import Station
from django.views.generic import ListView
from .models import Station

class StationListView(ListView):
    model = Station
    template_name = 'gestion_des_stations/list_stations.html'  
    context_object_name = 'stations'         
=======
from django.shortcuts import render
from .models import Station
from django.views.generic import ListView
from .models import Station

class StationListView(ListView):
    model = Station
    template_name = 'gestion_des_stations/list_stations.html'  
    context_object_name = 'stations'         
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
