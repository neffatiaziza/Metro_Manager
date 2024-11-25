from django.db import models
from gestion_clients.models import AppClient
from django.utils import timezone
from django.core.exceptions import ValidationError


def validate_image_size(value):
    max_size = 5 * 1024 * 1024  # 5 Mo
    if value.size > max_size:
        raise ValidationError("La taille de la photo ne doit pas dépasser 5 Mo.")


def validate_image_type(value):
    valid_extensions = [".jpg", ".jpeg", ".png"]
    if not any(value.name.endswith(ext) for ext in valid_extensions):
        raise ValidationError("Le fichier doit être une image au format JPEG ou PNG.")


class Reclamation(models.Model):
    # Enumeration choices for Type_reclamation
    RETARD = "retard"
    ACCIDENT = "accident"
    BOUCHON = "bouchon"
    ZONE_TRAVAUX = "zone_travaux"
    VOIE_FERMEE = "voie_fermee"
    OBJET_SUR_TRAJECTOIR = "objet_sur_trajectoir"

    TYPE_RECLAMATION_CHOICES = [
        (RETARD, "Retard"),
        (ACCIDENT, "Accident"),
        (BOUCHON, "Bouchon"),
        (ZONE_TRAVAUX, "Zone de travaux"),
        (VOIE_FERMEE, "Voie fermée"),
        (OBJET_SUR_TRAJECTOIR, "Objet sur trajectoir"),
    ]

    # Enumeration choices for Etat
    EN_ATTENTE = "en_attente"
    RESOLUE = "resolue"

    ETAT_CHOICES = [
        (EN_ATTENTE, "En attente"),
        (RESOLUE, "Résolue"),
    ]

    type_reclamation = models.CharField(max_length=50, choices=TYPE_RECLAMATION_CHOICES, verbose_name="Type")
    description = models.TextField()
    etat = models.CharField(max_length=50, choices=ETAT_CHOICES,verbose_name="Etat")
    client = models.ForeignKey(AppClient, on_delete=models.CASCADE)
    photo = models.ImageField(
        upload_to="uploads/reclamations/",
        blank=True,
        null=True,
        validators=[validate_image_size, validate_image_type],
    )
    date_reclamation = models.DateTimeField(default=timezone.now, verbose_name="Date")
    reponse = models.TextField(null=True, blank=True,verbose_name="Réponse")

    rating = models.IntegerField(
        null=True,
        blank=True,
        choices=[(i, str(i)) for i in range(1, 6)],  # Notes de 1 à 5
        verbose_name="Evaluation"
    )

    def save(self, *args, **kwargs):
        # Si la réclamation est nouvelle, l'état est défini sur "en attente"
        if not self.pk:
            self.etat = self.EN_ATTENTE
        # Si une réponse est ajoutée, l'état passe à "résolue"
        elif self.reponse and self.etat == self.EN_ATTENTE:
            self.etat = self.RESOLUE
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.get_type_reclamation_display()} - {self.description[:20]}..."





    


