<<<<<<< HEAD
from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from django.utils import timezone

class AppClient(AbstractUser):
    username = models.CharField(unique=True, max_length=255)
    last_name = models.CharField(max_length=250)
    first_name = models.CharField(max_length=250)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    password = models.CharField(max_length=128, default='')  
    adress = models.CharField(max_length=128, default='')
    date_created = models.DateTimeField(default=timezone.now)
    
    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ['email', 'first_name', 'last_name', 'phone', 'adress']  # Champs obligatoires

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
        return self.first_name

    class Meta:
        verbose_name = 'Client'
  
class Ticket(models.Model):
    depart = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"Ticket de {self.depart} à {self.destination} - Prix: {self.prix} TND"

    @classmethod
    def calculer_prix(cls, depart, destination):
        # Implémentez ici votre logique pour calculer le prix
        # Par exemple :
        prix_mapping = {
            ('Tunis Marine', 'BenArous'): 3.00,
            ('Tunis Marine', 'Le Kram'): 4.00,
            # Ajoutez d'autres combinaisons
        }
        return prix_mapping.get((depart, destination), 0.00)
=======
from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from django.utils import timezone

class AppClient(AbstractUser):
    username = models.CharField(unique=True, max_length=255)
    last_name = models.CharField(max_length=250)
    first_name = models.CharField(max_length=250)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    password = models.CharField(max_length=128, default='')  
    adress = models.CharField(max_length=128, default='')
    date_created = models.DateTimeField(default=timezone.now)
    
    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = ['email', 'first_name', 'last_name', 'phone', 'adress']  # Champs obligatoires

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
        return self.first_name

    class Meta:
        verbose_name = 'Client'
  
class Ticket(models.Model):
    depart = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    
    def __str__(self):
        return f"Ticket de {self.depart} à {self.destination} - Prix: {self.prix} TND"

    @classmethod
    def calculer_prix(cls, depart, destination):
        # Implémentez ici votre logique pour calculer le prix
        # Par exemple :
        prix_mapping = {
            ('Tunis Marine', 'BenArous'): 3.00,
            ('Tunis Marine', 'Le Kram'): 4.00,
            # Ajoutez d'autres combinaisons
        }
        return prix_mapping.get((depart, destination), 0.00)
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
