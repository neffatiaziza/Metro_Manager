# gestion_conge/forms.py

from django import forms
from .models import Conge
from datetime import date
from django.core.exceptions import ValidationError


class CongeForm(forms.ModelForm):
    class Meta:
        model = Conge
        fields = ["date_conge", "type_conge", "duree", "cause", "description", "status"]
        widgets = {
            "date_conge": forms.DateInput(attrs={"type": "date"}),
            "duree": forms.NumberInput(attrs={"min": 1}),
        }
        labels = {
            "date_conge": "Date de congé",
            "type_conge": "Type de congé",
            "duree": "Durée (en jours)",
            "cause": "Cause",
            "description": "Description",
            "status": "Statut du congé",
        }

    def clean_date_conge(self):
        date_conge = self.cleaned_data.get("date_conge")
        if date_conge > date.today():
            raise ValidationError("La date de congé ne peut pas être dans le futur.")
        return date_conge

    def clean_duree(self):
        duree = self.cleaned_data.get("duree")
        if duree is None or duree <= 0:
            raise ValidationError("La durée doit être supérieure à 0.")
        elif duree > 14:
            raise ValidationError("La durée du congé ne peut pas dépasser 14 jours.")
        return duree
