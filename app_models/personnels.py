from django.db import models
from django.core.exceptions import ValidationError
from datetime import date
from .metro import Metro


class Personnel(models.Model):
	STATUT_CHOICES = [
		('ACTIF', 'Actif'),
		('INACTIF', 'Inactif'),
		('CONGE', 'En congé'),
		('SUSPENDU', 'Suspendu'),
	]

	nom_personnel = models.CharField(max_length=100)
	prenom_personnel = models.CharField(max_length=100)
	birthday = models.DateField()
	phone = models.CharField(max_length=20)
	email = models.EmailField(unique=True)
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
