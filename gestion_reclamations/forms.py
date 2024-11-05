from django import forms
from .models import Reclamation

class ReclamationForm(forms.ModelForm):
    class Meta:
        model = Reclamation
        fields = ['type_reclamation', 'description']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Décrivez votre problème ici...'}),
        }
        labels = {
            'type_reclamation': 'Type de réclamation',
            'description': 'Description',
        }
