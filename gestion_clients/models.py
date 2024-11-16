from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from django.utils import timezone
from django.core.validators import RegexValidator, MinLengthValidator


class AppClient(AbstractUser):
    username = models.CharField(
        unique=True,
        max_length=50,
        validators=[
            RegexValidator(
                regex="^[a-zA-Z0-9]*$", message="Username must be alphanumeric ! "
            )
        ],
    )
    last_name = models.CharField(
        max_length=50,
        validators=[
            RegexValidator(
                regex="^[a-zA-Z]*$", message="Last name must contain only letters"
            )
        ],
    )
    first_name = models.CharField(
        max_length=50,
        validators=[
            RegexValidator(
                regex="^[a-zA-Z]*$", message="First name must contain only letters"
            )
        ],
    )
    email = models.EmailField(
        unique=True,
        max_length=255,
        validators=[
            RegexValidator(
                regex=r"^[\w\.-]+@[\w\.-]+\.[a-zA-Z]{2,}$",
                message="The email must be in the format @%.com",
            )
        ],
    )
    phone = models.CharField(
        max_length=8,
        validators=[
            RegexValidator(
                regex=r"^\d{8}$",
                message="The phone number must contain exactly 8 digits",
            )
        ],
    )
    password = models.CharField(
        max_length=128,
        default="",
        validators=[
            MinLengthValidator(
                6, message="Password must contain at least 6 characters"
            ),
            RegexValidator(
                regex=r"^(?=.*[0-9])(?=.*[#@$!%*?&])[A-Za-z0-9#@$!%*?&]{6,}$",
                message="The password must contain at least one number and a symbol like #, @, $",
            ),
        ],
    )
    adress = models.CharField(
        max_length=50,
        default="",
        validators=[
            RegexValidator(
                regex="^[a-zA-Z]*$", message="Adress must contain only letters"
            )
        ],
    )
    date_created = models.DateTimeField(default=timezone.now)

    USERNAME_FIELD = "username"
    REQUIRED_FIELDS = [
        "email",
        "first_name",
        "last_name",
        "phone",
        "adress",
    ]  # Champs obligatoires

    groups = models.ManyToManyField(
        Group, related_name="appclient_set", blank=True  # Set a unique related name
    )
    user_permissions = models.ManyToManyField(
        Permission,
        related_name="appclient_set_permissions",  # Set a unique related name
        blank=True,
    )

    def __str__(self):
        return self.first_name

    class Meta:
        verbose_name = "Client"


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
            ("Tunis Marine", "BenArous"): 3.00,
            ("Tunis Marine", "Le Kram"): 4.00,
            # Ajoutez d'autres combinaisons
        }
        return prix_mapping.get((depart, destination), 0.00)
