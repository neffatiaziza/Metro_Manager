from django.db import models
from datetime import date
from django.core.exceptions import ValidationError
from gestion_personnels.models import Personnel
from datetime import timedelta


class Conge(models.Model):
    change_list_template = "admin/gestion_conge/conge/change_list.html"
    TYPE_CHOICES = [
        ("ANNUEL", "Annuel"),
        ("MALADIE", "Maladie"),
        ("MATERNITE", "Maternité"),
        ("PATERNITE", "Paternité"),
        ("AUTRE", "Autre"),
    ]
    STATUS_CHOICES = [
        ("EN_ATTENTE", "En attente"),
        ("APPROUVE", "Approuvé"),
        ("REJETE", "Rejeté"),
    ]

    personnel = models.ForeignKey(
        Personnel, on_delete=models.CASCADE, related_name="conges"
    )
    date_conge = models.DateField()
    type_conge = models.CharField(max_length=20, choices=TYPE_CHOICES)
    duree = models.PositiveIntegerField(help_text="Durée en jours")
    cause = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    status = models.CharField(
        max_length=20, choices=STATUS_CHOICES, default="EN_ATTENTE"
    )
    date_validation = models.DateTimeField(blank=True, null=True)

    def clean(self):
        if self.date_conge is None:
            raise ValidationError("La date de congé est obligatoire.")

        # Vérifier si duree est définie
        if self.duree is None:
            raise ValidationError("La durée est obligatoire.")

        # S'assurer que la date n'est pas dans le futur
        if self.date_conge > date.today():
            raise ValidationError("La date de congé ne peut pas être dans le futur.")

        # Vérifier la durée maximale
        if self.duree > 14:
            raise ValidationError("La durée du congé ne peut pas dépasser 14 jours.")
        overlapping_leaves = Conge.objects.filter(
            personnel=self.personnel,
            date_conge__lte=self.date_conge,
            date_conge__gte=self.date_conge - timedelta(days=self.duree),
        ).exclude(id=self.id)
        if overlapping_leaves.exists():
            raise ValidationError("Il existe déjà un congé pour cette période.")

    class Meta:
        verbose_name = "Congé"
        verbose_name_plural = "Congés"
        ordering = ["-date_conge"]

    def __str__(self):
        return f"{self.type_conge} - {self.date_conge} - {self.personnel} - {self.get_status_display()}"
