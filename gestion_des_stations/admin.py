from django.contrib import admin
from .models import Station
from django.utils.translation import gettext_lazy as _
from .models import Station, StationHistory
import matplotlib.pyplot as plt
from io import BytesIO
from django.http import HttpResponse
from django.contrib import admin
from django.utils.safestring import mark_safe
from .models import Station
from .models import StationHistory
from django.db.models import Count
import base64
from django.utils.html import format_html
from django.urls import reverse
# Register your models here.
class StationAdmin(admin.ModelAdmin):
    change_list_template = "admin/station_changelist.html" 
    list_display = ('nom_station', 'emplacement', 'status', 'type', 'latitude', 'longitude')  # Ajout des champs
    #search_fields = ['nom_station', 'emplacement', 'status', 'type']
    list_filter = ['status', 'type','nom_station']
    ordering = ['nom_station']
    
    fieldsets = (
        (None, {
            'fields': ('nom_station', 'emplacement', 'latitude', 'longitude')  # Ajout des champs
        }),
        ('Détails de station', {
            'fields': ('status', 'type'),
        }),
    )
    
    
    def save_model(self, request, obj, form, change):
        # Enregistrer l'utilisateur qui effectue la modification
        user = request.user
        # Si c'est une création, l'action est "added", sinon "updated"
        action = "added" if not change else "updated"
        
         # Capture les anciennes données avant la modification
        if change:
            old_instance = Station.objects.get(pk=obj.pk)
            previous_data = {
                f"Nom de la station: {old_instance.nom_station}, "
                f"Emplacement: {old_instance.emplacement}, "
                f"Statut: {old_instance.status}, "
                f"Type: {old_instance.type}"
            }
        else:
            previous_data = None  # Pas de données précédentes si c'est une création
        
        # Sauvegarder l'objet
        super().save_model(request, obj, form, change)
        
        # Enregistrer dans l'historique
        StationHistory.objects.create(
            station=obj,
            action=action,
            modified_by=user,
            previous_data=str(previous_data) if previous_data else None
        )
    
    
    

admin.site.register(Station, StationAdmin)
