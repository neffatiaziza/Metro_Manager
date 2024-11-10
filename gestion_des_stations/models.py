<<<<<<< HEAD
from django.db import models

class Station(models.Model):
    nom_station = models.CharField(max_length=200)
    emplacement = models.CharField(max_length=200)
    status = models.CharField(max_length=100)
    type = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Station"
=======
from django.db import models

class Station(models.Model):
    nom_station = models.CharField(max_length=200)
    emplacement = models.CharField(max_length=200)
    status = models.CharField(max_length=100)
    type = models.CharField(max_length=100)

    class Meta:
        verbose_name = "Station"
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
        verbose_name_plural = "Stations"