<<<<<<< HEAD
from django.db import models
from gestion_clients.models import AppClient
from django.core.exceptions import ValidationError 
from django.core.validators import FileExtensionValidator ,MinLengthValidator
from  django.utils import timezone
from datetime import timedelta


def titleValidation(input):
	parts = input.split(' ')

	if len(parts) < 2 and len(parts[0]) > 4 and len(parts[1]) > 4 :
		raise ValidationError("title must Containt atleast 2 words.")



def EndDateValidation(input):
    today = timezone.now()
    one_month_later = today + timedelta(days=30)
    
    if input < one_month_later:
        raise ValidationError("End Date must be at least one month from today.")

class Abonnement(models.Model):

	title = models.CharField(max_length=128 ,validators=[titleValidation] )

	
	# Enumeration choices for Type_abonnement
	
	TYPES_CHOICES = [
		('mensuel', 'Mensuel'),
		('annual', 'Annuel'),
		('etudiant', 'Etudiant'),
	]
	type_abonnement = models.CharField(max_length=20, choices=TYPES_CHOICES , verbose_name="Type d'abonnement")

	duree_abonnement = models.IntegerField(null=False ,blank=False ,verbose_name="Duree d'abonnement (En Jours)")  # Duration in months or other units
	prix_abonnement = models.DecimalField(max_digits=10, decimal_places=2 ,verbose_name="Prix d'abonnement (En $)")  # Price with 2 decimal places
	statut_abonnement = models.TextField(blank=False ,null=False ,validators=[MinLengthValidator(55)]  ,verbose_name="Statut d'abonnement")  # Status of the subscription
	Confirmed = models.BooleanField(default=False)

	created_at = models.DateTimeField(auto_now_add=True ,verbose_name="Date de creation d'Abonnement")
	updated_at = models.DateTimeField(auto_now=True ,verbose_name="Date de modification d'abonnement")
	ends_at = models.DateTimeField(null=False ,blank=False ,validators=[EndDateValidation] ,verbose_name="Date de fin de validité de l'abonnement")

	program = models.FileField(upload_to='gestion_abonnements/Images/' ,validators=[FileExtensionValidator(allowed_extensions=['png' ,'jpg' ,'jpeg'] ,message="Invalid file extension. \nPlease upload a file with one of the following extensions: .jpg, .jpeg, or .png.")])

	Abonnements = models.ManyToManyField(AppClient,through='Achat', related_name='registrations')

	def __str__(self):
		return self.title


class Achat(models.Model):
	date_achat = models.DateTimeField(auto_now_add=True)

	client = models.ForeignKey(
		AppClient,
		on_delete=models.CASCADE,
		related_name='achats'
	)
	abonnement = models.ForeignKey(
		Abonnement,
		on_delete=models.CASCADE,
		related_name='achats'
	)

	renouvellement_auto = models.BooleanField(default=True) 

	def clean(self):

		if Achat.objects.filter(client=self.client ,abonnement=self.abonnement).count() >= 1 :
			raise ValidationError("Subscription Already Bought !")

	def __str__(self):
		return f"Achat {self.date_achat} - {self.abonnement.title}"
	
=======
from django.db import models
from gestion_clients.models import AppClient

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

	client = models.ManyToManyField(AppClient,through='Achat', related_name='achat_abonnements')
	def __str__(self):
		return f"{self.type_abonnement} - {self.statut_abonnement}"



class Achat(models.Model):
	date_achat = models.DateTimeField(auto_now_add=True)
	abonnement = models.ForeignKey(Abonnement, on_delete=models.CASCADE)
	client = models.ForeignKey(
		AppClient,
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
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
