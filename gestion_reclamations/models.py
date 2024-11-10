from django.db import models
from gestion_clients.models import AppClient
<<<<<<< HEAD
from django.utils import timezone
from django.core.exceptions import ValidationError


def validate_image_size(value):
    max_size = 5 * 1024 * 1024  # 5 Mo
    if value.size > max_size:
        raise ValidationError("La taille de la photo ne doit pas dépasser 5 Mo.")

def validate_image_type(value):
    valid_extensions = ['.jpg', '.jpeg', '.png']
    if not any(value.name.endswith(ext) for ext in valid_extensions):
        raise ValidationError("Le fichier doit être une image au format JPEG ou PNG.")
=======
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e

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
<<<<<<< HEAD
    photo = models.ImageField(upload_to='uploads/reclamations/', blank=True, null=True,validators=[validate_image_size, validate_image_type]) 
    date_reclamation = models.DateTimeField(default=timezone.now)
    reponse = models.TextField(null=True, blank=True)

    def __str__(self):
        return f"{self.get_type_reclamation_display()} - {self.description[:20]}..."
    
=======

    def __str__(self):
        return f"{self.get_type_reclamation_display()} - {self.description[:20]}..."
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
