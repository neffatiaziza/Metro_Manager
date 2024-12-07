from django.db import models
from gestion_clients.models import AppClient
from django.core.exceptions import ValidationError 
from django.core.validators import FileExtensionValidator ,MinLengthValidator ,MaxValueValidator
from  django.utils import timezone
from datetime import timedelta
import qrcode
from io import BytesIO
from django.core.files import File
from PIL import Image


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

	duree_abonnement = models.IntegerField(null=False ,blank=False ,verbose_name="Duree d'abonnement (En Jours)") 
	prix_abonnement = models.DecimalField(max_digits=10, decimal_places=2 ,verbose_name="Prix d'abonnement (En $)")  
	statut_abonnement = models.TextField(blank=False ,null=False ,validators=[MinLengthValidator(55)]  ,verbose_name="Statut d'abonnement") 
	Confirmed = models.BooleanField(default=False)

	created_at = models.DateTimeField(auto_now_add=True ,verbose_name="Date de creation d'Abonnement")
	updated_at = models.DateTimeField(auto_now=True ,verbose_name="Date de modification d'abonnement")
	ends_at = models.DateTimeField(null=False ,blank=False ,validators=[EndDateValidation] ,verbose_name="Date de fin de validité de l'abonnement")

	program = models.FileField(upload_to='gestion_abonnements/Images/' ,validators=[FileExtensionValidator(allowed_extensions=['png' ,'jpg' ,'jpeg'] ,message="Invalid file extension. \nPlease upload a file with one of the following extensions: .jpg, .jpeg, or .png.")])

	Abonnements = models.ManyToManyField(AppClient,through='Achat', related_name='registrations')

	ratings = models.ManyToManyField(AppClient,through='Rating', related_name='ratings_abonnement')

	def __str__(self):
		return self.title
	

class Rating(models.Model):

	date_rating = models.DateTimeField(auto_now_add=True)

	client = models.ForeignKey(
		AppClient,
		on_delete=models.CASCADE,
		related_name='rating'
	)
	abonnement = models.ForeignKey(
		Abonnement,
		on_delete=models.CASCADE,
		related_name='rating'
	)
	description = models.TextField()

	rate = models.IntegerField()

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

	Qr_achat = models.ImageField(upload_to='gestion_abonnements/qr_codes/', blank=True ,verbose_name='Qr Code')

	def save(self ,*args ,**kwargs ):

		qr_image = qrcode.make(f'{self.client.id}-{self.abonnement.id}')

			# Ensure qr_image is an RGB image
		if qr_image.mode != 'RGB':
			qr_image = qr_image.convert('RGB')

# Create a new white canvas to paste the QR code on
		qr_obj = Image.new('RGB', (300, 300), 'white')

		# Calculate the position to center the QR code on the canvas
		qr_width, qr_height = qr_image.size
		x_offset = (300 - qr_width) // 2
		y_offset = (300 - qr_height) // 2

		# Paste the QR code onto the white canvas
		qr_obj.paste(qr_image, (x_offset, y_offset))

		# Save the final image to a file-like object
		file_name = f'{self.client.id}-{self.abonnement.id}-qr.png'
		stream = BytesIO()
		qr_obj.save(stream, 'PNG')
		stream.seek(0)

		self.Qr_achat.save(file_name ,File(stream) ,save=False)
		qr_obj.close()
		super().save(*args ,**kwargs)

	def __str__(self):
		return f"Achat {self.date_achat} - {self.abonnement.title}"
	
	
	