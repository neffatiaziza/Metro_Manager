from django.db import models
from django.core.exceptions import ValidationError
import re
from django.conf import settings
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
    latitude = models.FloatField(default=0.0)  # Valeur par défaut pour éviter les conflits
    longitude = models.FloatField(default=0.0)


    class Meta:
        verbose_name = "Station"
        verbose_name_plural = "Stations"
        
class StationHistory(models.Model):
    station = models.ForeignKey(Station, on_delete=models.CASCADE, default=1)  # Utilise 'station' comme ForeignKey
    action = models.CharField(max_length=50)  # "added", "updated", "deleted"
    modified_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    modification_date = models.DateTimeField(auto_now_add=True)
    previous_data = models.TextField(blank=True, null=True)  # Pour stocker les données avant modification

    def __str__(self):
        return f"{self.station.nom_station} - {self.action} par {self.modified_by} le {self.modification_date}"