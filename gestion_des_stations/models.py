<<<<<<< HEAD
from django.db import models
from django.core.exceptions import ValidationError
import re
def validate_nom_station(value):
    # Vérifier que la valeur contient uniquement des lettres et des chiffres
    if not re.match("^[A-Za-z0-9]+$", value):
        raise ValidationError("Le champ doit contenir uniquement des lettres et des chiffres.")

def validate_status(value):
    valid_status = ['en service', 'hors service', 'en maintenance']
    if value not in valid_status:
        raise ValidationError(f"Le statut doit être l'un des suivants : {', '.join(valid_status)}.")

def validate_type(value):
    valid_types = ['intermediaire', 'terminus']
    if value not in valid_types:
        raise ValidationError(f"Le type doit être l'un des suivants : {', '.join(valid_types)}.")


class Station(models.Model):
    nom_station = models.CharField(max_length=200, validators=[validate_nom_station])
    emplacement = models.CharField(max_length=200)
    status = models.CharField(max_length=100, validators=[validate_status])
    type = models.CharField(max_length=100, validators=[validate_type])

    class Meta:
        verbose_name = "Station"
=======
from django.db import models

class Station(models.Model):
    nom_station = models.CharField(max_length=200)
    emplacement = models.CharField(max_length=200)
    status = models.CharField(max_length=100)
    type = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Station"
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
        verbose_name_plural = "Stations"