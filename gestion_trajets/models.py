<<<<<<< HEAD
from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator, RegexValidator
from django.core.exceptions import ValidationError
from gestion_des_stations.models import Station
from datetime import date

def validate_future_date(value):
    if value < date.today():
        raise ValidationError('La date ne peut pas être dans le passé.')

def validate_ligne_trajet(value):
    if not value.strip():
        raise ValidationError('La ligne de trajet ne peut pas être vide.')

class Trajet(models.Model):
    STATUT_CHOICES = [
        ('PLANIFIE', 'Planifié'),
        ('EN_COURS', 'En cours'),
        ('TERMINE', 'Terminé'),
        ('ANNULE', 'Annulé'),
    ]

    ligne_trajet = models.CharField(
        max_length=100,
        validators=[
            validate_ligne_trajet,
            RegexValidator(
                regex=r'^[A-Za-z0-9\s-]+$',
                message='La ligne de trajet ne peut contenir que des lettres, chiffres, espaces et tirets.'
            )
        ]
    )
    
    statut_trajet = models.CharField(
        max_length=100,
        choices=STATUT_CHOICES,
        validators=[
            RegexValidator(
                regex=r'^(PLANIFIE|EN_COURS|TERMINE|ANNULE)$',
                message='Statut invalide.'
            )
        ]
    )
    
    date_trajet = models.DateField(
        default=date.today,
        validators=[validate_future_date]
    )
    
    duree_trajet = models.IntegerField(
        null=True,
        validators=[
            MinValueValidator(1, message='La durée doit être supérieure à 0 minutes.'),
            MaxValueValidator(1440, message='La durée ne peut pas dépasser 24 heures (1440 minutes).')
        ]
    )
    
    prix_trajet = models.FloatField(
        null=True,
        validators=[
            MinValueValidator(0.0, message='Le prix ne peut pas être négatif.'),
            MaxValueValidator(1000.0, message='Le prix ne peut pas dépasser 1000.')
        ]
    )
    
    station_depart = models.ForeignKey(
        Station,
        on_delete=models.CASCADE,
        related_name='station_depart',
        null=True
    )
    
    station_arrivee = models.ForeignKey(
        Station,
        on_delete=models.CASCADE,
        related_name='station_arrivee',
        null=True
    )

    def clean(self):
        if self.station_depart == self.station_arrivee and self.station_depart is not None:
            raise ValidationError('La station de départ et d\'arrivée ne peuvent pas être identiques.')
        
        if bool(self.station_depart) != bool(self.station_arrivee):
            raise ValidationError('Les stations de départ et d\'arrivée doivent être toutes les deux définies ou toutes les deux null.')

class StationsRelation(models.Model):
    station_depart = models.ForeignKey(
        Station,
        on_delete=models.CASCADE,
        related_name='station_depart_relation',
        null=True
    )
    
    station_arrivee = models.ForeignKey(
        Station,
        on_delete=models.CASCADE,
        related_name='station_arrivee_relation',
        null=True
    )

    def clean(self):
        if self.station_depart == self.station_arrivee and self.station_depart is not None:
            raise ValidationError('La station de départ et d\'arrivée ne peuvent pas être identiques.')
        
        if bool(self.station_depart) != bool(self.station_arrivee):
            raise ValidationError('Les stations de départ et d\'arrivée doivent être toutes les deux définies ou toutes les deux null.')

    class Meta:
        unique_together = ['station_depart', 'station_arrivee']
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
    
    
    
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
