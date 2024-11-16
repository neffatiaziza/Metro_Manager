from django import forms
from .models import AppClient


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
            "password",
        ]

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])  # Hash le mot de passe
        if commit:
            user.save()
        return user
