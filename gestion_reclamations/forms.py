from django import forms
from .models import Reclamation
from django.core.exceptions import ValidationError


class ReclamationForm(forms.ModelForm):
    # Rendre la photo optionnelle et permettre les fichiers vides
    photo = forms.ImageField(allow_empty_file=True, required=False)

    class Meta:
        model = Reclamation
        fields = [
            "type_reclamation",
            "description",
            "photo",
        ]  # Inclure tous les champs nécessaires
        widgets = {
            "description": forms.Textarea(
                attrs={"rows": 4, "placeholder": "Décrivez votre problème ici..."}
            ),  # Personnalisation de l'apparence
        }
        labels = {
            "type_reclamation": "Type de réclamation",
            "description": "Description",
        }

    # Personnaliser la validation du champ photo pour permettre les fichiers vides
    def clean_photo(self):
        photo = self.cleaned_data.get("photo")
        if not photo:
            return None  # Retourner None si aucune photo n'est fournie (valeur optionnelle)
        return photo
