from django.apps import AppConfig


class GestionDesStationsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'gestion_des_stations'
    def ready(self):
        import gestion_des_stations.signals  # Importez ici votre fichier de signaux