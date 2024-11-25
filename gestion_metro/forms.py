from django import forms
from .models import Rating


class StarRadioRenderer(forms.RadioSelect):
    template_name = "widgets/star_rating.html"  # Fichier pour le rendu des étoiles


class RatingForm(forms.ModelForm):
    class Meta:
        model = Rating
        fields = ["rating", "comment"]
        widgets = {
            "rating": forms.RadioSelect(
                choices=[
                    (1, "⭐"),
                    (2, "⭐⭐"),
                    (3, "⭐⭐⭐"),
                    (4, "⭐⭐⭐⭐"),
                    (5, "⭐⭐⭐⭐⭐"),
                ]
            ),
            "comment": forms.Textarea(
                attrs={
                    "rows": 4,
                    "placeholder": "Ajoutez un commentaire (optionnel)",
                    "class": "form-control",
                }
            ),
        }
