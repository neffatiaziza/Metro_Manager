<<<<<<< HEAD
from django.db import models
from django.core.exceptions import ValidationError
from datetime import date
from gestion_metro.models import Metro
from gestion_clients.models import AppClient

def validate_birthday(value):
    if value >= date.today():
        raise ValidationError("La date de naissance doit être dans le passé.")
def validate_poste(value):
    valid_postes = ['chauffeur', 'controlleur']
    if value not in valid_postes:
        raise ValidationError(f"{value} is not a valid poste. Choose either 'chauffeur' or 'controlleur'.")


class Personnel(AppClient):
    STATUT_CHOICES = [
        ('ACTIF', 'Actif'),
        ('INACTIF', 'Inactif'),
        ('CONGE', 'En congé'),
        ('SUSPENDU', 'Suspendu'),
    ]

    POSTE_CHOICES = [
        ('chauffeur', 'Chauffeur'),
        ('controlleur', 'Controlleur'),
    ]

    birthday = models.DateField(validators=[validate_birthday])
    poste = models.CharField(
    max_length=100,
    choices=POSTE_CHOICES,
    validators=[validate_poste],
	)

    statut_emploi = models.CharField(
        max_length=20,
        choices=STATUT_CHOICES,
        default='ACTIF'
    )
    metro = models.ForeignKey(Metro, on_delete=models.CASCADE)
    date_embauche = models.DateField(auto_now_add=True)
    date_modification = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Personnel'
=======
from django.db import models

# Create your models here.
from django.db import models
from django.core.exceptions import ValidationError
from datetime import date
from gestion_metro.models import Metro
from gestion_clients.models import AppClient

class Personnel(AppClient):
	STATUT_CHOICES = [
		('ACTIF', 'Actif'),
		('INACTIF', 'Inactif'),
		('CONGE', 'En congé'),
		('SUSPENDU', 'Suspendu'),
	]


	birthday = models.DateField()
	poste = models.CharField(max_length=100)
	statut_emploi = models.CharField(
		max_length=20,
		choices=STATUT_CHOICES,
		default='ACTIF'
	)
	metro = models.ForeignKey(Metro, on_delete=models.CASCADE)
	# Additional useful fields
	date_embauche = models.DateField(auto_now_add=True)
	date_modification = models.DateTimeField(auto_now=True)
	class Meta:
		verbose_name = 'Personnel'
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
