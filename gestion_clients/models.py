from django.db import models
from django.contrib.auth.models import AbstractUser, Group, Permission
from django.utils import timezone
from django.core.validators import RegexValidator, MinLengthValidator
from django.core.exceptions import ValidationError
from django.utils.timezone import now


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

    # Correction ici : `date_of_birth` doit être un champ `models.DateField`, pas un formulaire
    date_of_birth = models.DateField(
        blank=True,  # Permet de ne pas remplir ce champ via les formulaires
        null=True,  # Permet de stocker des valeurs NULL dans la base de données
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

    def clean(self):
        # Vérifier si la date de naissance est renseignée
        if not self.date_of_birth:
            raise ValidationError(
                {"date_of_birth": "La date de naissance est obligatoire."}
            )

        # Vérifier que l'utilisateur a au moins 10 ans
        today = timezone.now().date()
        age = today.year - self.date_of_birth.year
        if today.month < self.date_of_birth.month or (
            today.month == self.date_of_birth.month
            and today.day < self.date_of_birth.day
        ):
            age -= 1

        if age < 10:
            raise ValidationError(
                {"date_of_birth": "L'utilisateur doit avoir au moins 10 ans."}
            )

    def get_age_group(self):
        today = timezone.now().date()
        age = today.year - self.date_of_birth.year
        if today.month < self.date_of_birth.month or (
            today.month == self.date_of_birth.month
            and today.day < self.date_of_birth.day
        ):
            age -= 1

        if age < 18:
            return "Moins de 18 ans"
        elif age < 30:
            return "18-30 ans"
        elif age < 50:
            return "31-50 ans"
        elif age < 70:
            return "51-70 ans"
        else:
            return "Plus de 70 ans"

    class Meta:
        verbose_name = "Client"


class Ticket(models.Model):
    depart = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    prix = models.DecimalField(max_digits=10, decimal_places=3)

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
