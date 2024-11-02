from django.db import models
from django.contrib.auth.models import AbstractUser

class Client(AbstractUser):
	username = models.CharField(unique=True,max_length=255)
	last_name = models.CharField(max_length=50)
	first_name = models.CharField(max_length=50)
	email = models.EmailField(unique=True)
	password = models.CharField(max_length=100)
	phone = models.CharField(max_length=15)
	
	type_client = models.CharField(max_length=100)
	USERNAME_FIELD = "username"
 
	def __str__(self):
		return f"{self.prenom} {self.nom}"