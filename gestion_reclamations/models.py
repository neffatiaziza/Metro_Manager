from django.db import models
from gestion_clients.models import AppClient

class Reclamation(models.Model):
    # Enumeration choices for Type_reclamation
    RETARD = 'retard'
    ACCIDENT = 'accident'
    BOUCHON = 'bouchon'
    ZONE_TRAVAUX = 'zone_travaux'
    VOIE_FERMEE = 'voie_fermee'
    OBJET_SUR_TRAJECTOIR = 'objet_sur_trajectoir'

    TYPE_RECLAMATION_CHOICES = [
        (RETARD, 'Retard'),
        (ACCIDENT, 'Accident'),
        (BOUCHON, 'Bouchon'),
        (ZONE_TRAVAUX, 'Zone de travaux'),
        (VOIE_FERMEE, 'Voie fermée'),
        (OBJET_SUR_TRAJECTOIR, 'Objet sur trajectoir'),
    ]

    # Enumeration choices for Etat
    EN_ATTENTE = 'en_attente'
    RESOLUE = 'resolue'

    ETAT_CHOICES = [
        (EN_ATTENTE, 'En attente'),
        (RESOLUE, 'Résolue'),
    ]

    type_reclamation = models.CharField(max_length=50, choices=TYPE_RECLAMATION_CHOICES)
    description = models.TextField()
    etat = models.CharField(max_length=50, choices=ETAT_CHOICES)
    client = models.ForeignKey(AppClient, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.get_type_reclamation_display()} - {self.description[:20]}..."