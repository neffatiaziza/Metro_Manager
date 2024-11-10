from django import forms
from .models import Reclamation
<<<<<<< HEAD
from django.core.exceptions import ValidationError


class ReclamationForm(forms.ModelForm):
    # Rendre la photo optionnelle et permettre les fichiers vides
    photo = forms.ImageField(allow_empty_file=True, required=False)

    class Meta:
        model = Reclamation
        fields = ['type_reclamation', 'description', 'photo']  # Inclure tous les champs nécessaires
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Décrivez votre problème ici...'}),  # Personnalisation de l'apparence
=======

class ReclamationForm(forms.ModelForm):
    class Meta:
        model = Reclamation
        fields = ['type_reclamation', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Décrivez votre problème ici...'}),
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
        }
        labels = {
            'type_reclamation': 'Type de réclamation',
            'description': 'Description',
        }
<<<<<<< HEAD

    # Personnaliser la validation du champ photo pour permettre les fichiers vides
    def clean_photo(self):
        photo = self.cleaned_data.get('photo')
        if not photo:
            return None  # Retourner None si aucune photo n'est fournie (valeur optionnelle)
        return photo
=======
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
