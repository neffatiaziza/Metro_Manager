from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission

class AppClient(AbstractUser):
	username = models.CharField(unique=True,max_length=255)
	last_name = models.CharField(max_length=250)
	first_name = models.CharField(max_length=250)
	email = models.EmailField(unique=True)
	phone = models.CharField(max_length=15)
	
	USERNAME_FIELD = "username"


	groups = models.ManyToManyField(
		Group,
		related_name='appclient_set',  # Set a unique related name
		blank=True
	)
	user_permissions = models.ManyToManyField(
		Permission,
		related_name='appclient_set_permissions',  # Set a unique related name
		blank=True
	)

	def __str__(self):
		return ""

	class Meta:
		verbose_name = 'Client'
     