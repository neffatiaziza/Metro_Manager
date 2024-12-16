from django.urls import path
from . import views
from .views import StationListView
from .views import view_station_history
urlpatterns = [
    
    path('liststations/', StationListView.as_view(), name='afficher_stations'),
    path('history/', view_station_history, name='station_history'),
    path('export_history_pdf/', views.export_station_history_to_pdf, name='export_station_history_to_pdf'),  # Nouvelle URL
    path('stations/data/', views.station_data, name='station_data'),
    path('map/', views.station_map, name='station_map'),
]
