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
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
