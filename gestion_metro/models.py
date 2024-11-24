from django.db import models
from gestion_des_stations.models import Station
from django.core.exceptions import ValidationError
from django.utils import timezone

def validate_future_date(value):
    if value < timezone.now().date():
        raise ValidationError("The date cannot be in the past.")
    
def validate_numero_metro(value):
    if value <= 0:
        raise ValidationError("The metro number must be a positive integer.")
        
def validate_time(value):
    if value:
        if value < timezone.datetime.strptime("06:00", "%H:%M").time() or \
           value > timezone.datetime.strptime("23:00", "%H:%M").time():
            raise ValidationError("The metro time must be between 06:00 and 23:00.")

class Metro(models.Model):
    numero_metro = models.IntegerField('numero', unique=True, validators=[validate_numero_metro])
    day = models.DateField(null=True, validators=[validate_future_date])
    time = models.TimeField(null=True, validators=[validate_time])
    choice = (("Fonctionnel", "Fonctionnel"), ("Non-Fonctionnel", "Non-Fonctionnel"))
    departure_station = models.ForeignKey(Station, on_delete=models.CASCADE, related_name='station_departure')
    etat = models.CharField(choices=choice, max_length=100)
    message = models.TextField('message', blank=True, null=True)
    arrival_station = models.ForeignKey(Station, on_delete=models.CASCADE, null=True, related_name='station_arrival')
<<<<<<< HEAD
    image=image = models.ImageField(upload_to='metro_images/',null=True,)
=======

>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
    def __str__(self):
        return f"Metro {self.numero_metro}"

    def clean(self):
        # Ensure that time is not in the past for today's date
        if self.day == timezone.now().date() and self.time < timezone.now().time():
            raise ValidationError("The time cannot be in the past for today's date.")
        
        # Ensure that departure_station is different from arrival_station
        if self.departure_station == self.arrival_station:
            raise ValidationError("Departure station and arrival station must be different.")
<<<<<<< HEAD




from django.conf import settings


class Rating(models.Model):
    metro = models.ForeignKey('Metro', on_delete=models.CASCADE, related_name='ratings')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='ratings')
    rating = models.PositiveSmallIntegerField()
    comment = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user} - {self.metro} - {self.rating} étoiles"
=======
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
