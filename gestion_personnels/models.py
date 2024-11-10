<<<<<<< HEAD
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
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
		verbose_name = 'Personnel'