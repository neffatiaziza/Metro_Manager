from django.db import models

# new comment 

class Trajet(models.Model):
    ligne_trajet = models.CharField(max_length=100)
    statut_trajet = models.CharField(max_length=100)
    
    
    