from django import forms
from .models import AppClient
from django.utils.timezone import now
from django.core.exceptions import ValidationError


class ClientForm(forms.ModelForm):
    class Meta:
        model = AppClient
        fields = [
            "username",
            "first_name",
            "last_name",
            "email",
            "phone",
            "adress",
            "date_of_birth",
            "password",
        ]

    date_of_birth = forms.DateField(
        widget=forms.DateInput(
            attrs={"type": "date", "class": "form-control"}
        ),  # Utilisation du widget DateInput
        required=True,  # Assurez-vous que ce champ est requis, ou ajustez selon vos besoins
    )

    def clean_date_of_birth(self):
        date_of_birth = self.cleaned_data.get("date_of_birth")
        if date_of_birth:
            today = now().date()
            age = today.year - date_of_birth.year
            if today.month < date_of_birth.month or (
                today.month == date_of_birth.month and today.day < date_of_birth.day
            ):
                age -= 1
            if age < 10:
                raise ValidationError("L'utilisateur doit avoir au moins 10 ans.")
        return date_of_birth

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])  # Hash le mot de passe
        if commit:
            user.save()
        return user
