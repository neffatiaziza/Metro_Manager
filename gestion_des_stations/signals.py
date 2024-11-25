from django.db.models.signals import post_save, pre_delete
from django.dispatch import receiver
from django.conf import settings
from .models import Station, StationHistory

@receiver(post_save, sender=Station)
def log_station_update(sender, instance, created, **kwargs):
    action = "added" if created else "updated"
    # Récupérer l'utilisateur d'une autre manière, par exemple via kwargs dans une vue
    user = kwargs.get('user')  # L'utilisateur doit être passé dans les kwargs
    # StationHistory.objects.create(
    #     station=instance,  # Utilise 'station' comme référence vers l'instance de Station
    #     action=action,
    #     modified_by=user  # Utilisation de l'utilisateur récupéré
    # )

@receiver(pre_delete, sender=Station)
def log_station_deletion(sender, instance, **kwargs):
    # Vous pouvez obtenir l'utilisateur de la même manière
    user = kwargs.get('user')  # Assurez-vous que l'utilisateur est passé dans kwargs lors de la suppression
    StationHistory.objects.create(
        station=instance,  # Utilise 'station' ici aussi
        action="deleted",
        modified_by=user
    )