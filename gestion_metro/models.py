from django.db import models
from gestion_des_stations.models import Station
 
class Metro(models.Model):
	numero_metro = models.IntegerField('numero',unique=True)
	day=models.DateField(null=True)
	time = models.TimeField(null=True)  # Assuming horaire is for scheduling time
	choice=(("Fonctionnel","Fonctionnel") ,("Non-Fonctionnel","Non-Fonctionnel"))
	station = models.ForeignKey(Station, on_delete=models.CASCADE,related_name='station')
    
	etat=models.CharField(choices=choice,max_length=100)
	message = models.TextField('message', blank=True, null=True)
	station_arrivee = models.ForeignKey(Station, on_delete=models.CASCADE, null=True,blank=True)  # Rendre le champ nullable

	

	
	def __str__(self):
			return f"Metro {self.numero_metro}"	