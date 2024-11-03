from django.db import models
from gestion_des_stations.models import Station
 
class Metro(models.Model):
	numero_metro = models.CharField(max_length=100)
	etat = models.CharField(max_length=100)
	horaire = models.TimeField()  # Assuming horaire is for scheduling time
	
	station = models.ForeignKey(Station, on_delete=models.CASCADE)
	
 
	def __str__(self):
			return f"Metro {self.numero_metro}"	