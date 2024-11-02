from django.db import models
from .client import Client

class Abonnement(models.Model):
	# Enumeration choices for Type_abonnement
	MENSUEL = 'mensuel'
	ANNUEL = 'annuel'
	ETUDIANT = 'etudiant'

	TYPES_CHOICES = [
		(MENSUEL, 'Mensuel'),
		(ANNUEL, 'Annuel'),
		(ETUDIANT, 'Etudiant'),
	]

	type_abonnement = models.CharField(max_length=20, choices=TYPES_CHOICES)
	duree_abonnement = models.IntegerField()  # Duration in months or other units
	prix_abonnement = models.DecimalField(max_digits=10, decimal_places=2)  # Price with 2 decimal places
	statut_abonnement = models.CharField(max_length=50)  # Status of the subscription
	renouvellement_auto = models.BooleanField(default=False)  # Auto-renewal flag

	client = models.ForeignKey(Client, on_delete=models.CASCADE)
	def __str__(self):
		return f"{self.get_type_abonnement_display()} - {self.statut_abonnement}"


class Achat(models.Model):
	date_achat = models.DateTimeField(auto_now_add=True)
	abonnement = models.ForeignKey(Abonnement, on_delete=models.CASCADE)
	client = models.ForeignKey(
		Client,
		on_delete=models.CASCADE,
		related_name='achats'
	)
	abonnement = models.ForeignKey(
		Abonnement,
		on_delete=models.CASCADE,
		related_name='achats'
	)
	def __str__(self):
		return f"Achat {self.date_achat} - {self.abonnement} - {self.client}"