from django.db import models
from datetime import date
from django.core.exceptions import ValidationError
from gestion_personnels.models import Personnel

class Conge(models.Model):
    TYPE_CHOICES = [
        ('ANNUEL', 'Annuel'),
        ('MALADIE', 'Maladie'),
        ('MATERNITE', 'Maternité'),
        ('PATERNITE', 'Paternité'),
        ('AUTRE', 'Autre'),
    ]

    personnel = models.ForeignKey(Personnel, on_delete=models.CASCADE, related_name='conges')
    date_conge = models.DateField()
    type_conge = models.CharField(max_length=20, choices=TYPE_CHOICES)
    duree = models.PositiveIntegerField(help_text="Durée en jours")
    cause = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    def clean(self):
        # Ensure date_conge is not None before performing the comparison
        if self.date_conge is None:
            raise ValidationError("La date de congé est obligatoire.")
        
        # Ensure the leave date is not in the future
        if self.date_conge > date.today():
            raise ValidationError("La date de congé ne peut pas être dans le futur.")
        
        # Ensure the duration is no more than 14 days
        if self.duree > 14:
            raise ValidationError("La durée du congé ne peut pas dépasser 14 jours.")

    class Meta:
        verbose_name = 'Congé'
        verbose_name_plural = 'Congés'
        ordering = ['-date_conge']

    def __str__(self):
        return f"{self.type_conge} - {self.date_conge} - {self.personnel}"
