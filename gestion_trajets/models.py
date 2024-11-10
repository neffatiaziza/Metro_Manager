<<<<<<< HEAD
from django.db import models
from gestion_des_stations.models import Station
from datetime import date
# new comment 

class Trajet(models.Model):
    ligne_trajet = models.CharField(max_length=100)
    statut_trajet = models.CharField(max_length=100)
    date_trajet = models.DateField(default=date.today)
    duree_trajet = models.IntegerField(null=True)
    prix_trajet = models.FloatField(null=True)
    station_depart = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='station_depart', null=True)
    station_arrivee = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='station_arrivee', null=True)
    
    
class StationsRelation(models.Model):
    station_depart = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='station_depart_relation', null=True)
    station_arrivee = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='station_arrivee_relation', null=True)
    
    
=======
from django.db import models
from gestion_des_stations.models import Station
from datetime import date
# new comment 

class Trajet(models.Model):
    ligne_trajet = models.CharField(max_length=100)
    statut_trajet = models.CharField(max_length=100)
    date_trajet = models.DateField(default=date.today)
    duree_trajet = models.IntegerField(null=True)
    prix_trajet = models.FloatField(null=True)
    station_depart = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='station_depart', null=True)
    station_arrivee = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='station_arrivee', null=True)
    
    
class StationsRelation(models.Model):
    station_depart = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='station_depart_relation', null=True)
    station_arrivee = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='station_arrivee_relation', null=True)
    
    
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
    