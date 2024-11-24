<<<<<<< HEAD
from django.contrib import admin
from gestion_reclamations.models import Reclamation
from django.utils.html import mark_safe
from django.contrib import messages

class ReclamationAdmin(admin.ModelAdmin):
    list_display = ('client', 'type_reclamation', 'description', 'date_reclamation', 'photo_display', 'reponse', 'etat')

    readonly_fields = ('client', 'type_reclamation', 'description', 'date_reclamation', 'photo')
    
    actions = ['supprimer_reclamation']

    def photo_display(self, obj):
        if obj.photo:
            return mark_safe(f'<img src="{obj.photo.url}" width="100" />')
        return "Pas d'image"

    photo_display.short_description = 'Photo'

    def save_model(self, request, obj, form, change):
        if not obj.pk:  # Lors de la création d'une réclamation (pas de clé primaire existante)
            obj.client = request.user  # L'utilisateur connecté est assigné comme client
        super().save_model(request, obj, form, change)

    # Action personnalisée pour supprimer une réclamation
    def supprimer_reclamation(self, request, queryset):
        # Ajoutez un message de confirmation avant la suppression
        if queryset.exists():
            count = queryset.delete()[0]
            self.message_user(request, f"{count} réclamation(s) supprimée(s) avec succès.", level=messages.SUCCESS)
        else:
            self.message_user(request, "Aucune réclamation sélectionnée.", level=messages.WARNING)
    
    supprimer_reclamation.short_description = "Supprimer les réclamations sélectionnées"

admin.site.register(Reclamation, ReclamationAdmin)
=======
from django.contrib import admin
from gestion_reclamations.models import Reclamation 


# Register your models here.


admin.site.register(Reclamation)
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
