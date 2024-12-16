from django.contrib import admin
from gestion_reclamations.models import Reclamation
from django.utils.html import mark_safe
from django.contrib import messages
from django.core.mail import send_mail
from django.db.models import Count
from django.utils.html import format_html
import matplotlib.pyplot as plt
from io import BytesIO
from django.http import HttpResponse
import base64
from django.core.mail import send_mail
from django.template.loader import render_to_string


class ReclamationAdmin(admin.ModelAdmin):
    list_display = (
        "client",
        "type_reclamation",
        "description",
        "date_reclamation",
        "photo_display",
        "reponse",
        "colored_etat",  # Méthode personnalisée pour colorier l'état
        # "rating",  # Affiche la note dans la liste
    )

    readonly_fields = (
        "client",
        "type_reclamation",
        "description",
        "date_reclamation",
        "photo",
        "etat", 
    )

    search_fields = ('client__username', 'description', 'type_reclamation', 'etat')
    list_filter = ('date_reclamation','etat','type_reclamation')
    list_per_page = 5 # Affiche 10 réclamations par page

    ordering = ("-date_reclamation", )  # Tri par défaut : par date (ordre décroissant)

    # list_display_links = ("type_reclamation", "etat")  # Permet de cliquer pour modifier
    
    # # Activation des colonnes triables directement dans l'interface admin
    # sortable_by = ["type_reclamation", "etat", "date_reclamation"]

        
    def colored_etat(self, obj):
        if obj.etat == "en_attente":
            return format_html(
                '<span style="color: white; background-color: red; padding: 5px 10px; border-radius: 5px; font-weight: bold;">{}</span>',
                obj.get_etat_display()  # Utilise get_etat_display() pour afficher la valeur lisible
            )
        elif obj.etat == "resolue":
            return format_html(
                '<span style="color: white; background-color: green; padding: 5px 10px; border-radius: 5px; font-weight: bold;">{}</span>',
                obj.get_etat_display()
            )
        return obj.get_etat_display()  # Si un autre état est présent, il s'affiche sans couleur

    colored_etat.short_description = "État"


    actions = ["supprimer_reclamation"]

    def photo_display(self, obj):
        if obj.photo:
            return mark_safe(f'<img src="{obj.photo.url}" width="100" />')
        return "Pas d'image"

    photo_display.short_description = "Photo"
    


    def save_model(self, request, obj, form, change):
        if not obj.pk:
            obj.client = request.user  # Associe l'utilisateur connecté comme client
            obj.etat = obj.EN_ATTENTE  # Par défaut "en attente"
        
    
        # Si l'admin ajoute une réponse
        if obj.reponse and obj.etat == obj.EN_ATTENTE:
            obj.etat = obj.RESOLUE 
            send_mail(
    "Mise à jour concernant votre réclamation",
    f"Bonjour {obj.client.first_name.capitalize()} {obj.client.last_name.capitalize()},\n\n"
    f"Nous souhaitons vous informer qu'une réponse a été apportée à votre réclamation soumise le {obj.date_reclamation.strftime('%Y-%m-%d %H:%M:%S')}.\n\n"
    f"Détails de votre réclamation :\n"
    f"- Référence : {obj.pk}\n"
    f"- Sujet : {obj.type_reclamation}\n\n"
    f"Réponse de notre équipe :\n"
    f"<b>{obj.reponse}</b>\n\n"
    "Si vous avez besoin de plus d’informations ou souhaitez discuter de cette réponse, "
    "n’hésitez pas à répondre directement à cet email ou à nous contacter via [email de contact] ou [numéro de téléphone].\n\n"
    "Nous restons à votre écoute et vous remercions pour votre confiance.\n\n"
    "Cordialement,\n"
    "[Nom de l’entreprise]",
    "neffatiaziza5@gmail.com",  # Remplace par l'email de l'expéditeur
    ["neffatiaziza5@gmail.com"],
    fail_silently=False,
    html_message=f"Bonjour {obj.client.first_name.capitalize()} {obj.client.last_name.capitalize()},<br><br>"
                 f"Nous souhaitons vous informer qu'une réponse a été apportée à votre réclamation soumise le {obj.date_reclamation.strftime('%Y-%m-%d %H:%M:%S')}.<br><br>"
                 f"Détails de votre réclamation :<br>"
                 f"- Référence : {obj.pk}<br>"
                 f"- Sujet : {obj.type_reclamation}<br><br>"
                 f"Réponse de notre équipe :<br>"
                 f"<b>{obj.reponse}</b><br><br>"
                 "Si vous avez besoin de plus d’informations ou souhaitez discuter de cette réponse, "
                 "n’hésitez pas à répondre directement à cet email ou à nous contacter.<br><br>"
                 "Nous restons à votre écoute et vous remercions pour votre confiance.<br><br>"
                 "Cordialement,<br>"
                 "Insight builders.",
)




                    # Préparer le sujet et le corps de l'email en utilisant un template



        #     send_mail(
        #     "Votre réclamation a été résolue",
        #     f"Bonjour {obj.client.first_name},\n\nVotre réclamation a été résolue. \nVoici la réponse :\n\n{obj.reponse}",
        #     "neffatiaziza5@gmail.com",  # Remplace par l'email de l'expéditeur
        #     [obj.client.email],
        #     fail_silently=True,
        # ) 

        super().save_model(request, obj, form, change)


    # Action personnalisée pour supprimer une réclamation
    def supprimer_reclamation(self, request, queryset):
        # Ajoutez un message de confirmation avant la suppression
        if queryset.exists():
            count = queryset.delete()[0]
            self.message_user(
                request,
                f"{count} réclamation(s) supprimée(s) avec succès.",
                level=messages.SUCCESS,
            )
        else:
            self.message_user(
                request, "Aucune réclamation sélectionnée.", level=messages.WARNING
            )

    supprimer_reclamation.short_description = "Supprimer les réclamations sélectionnées"


admin.site.register(Reclamation, ReclamationAdmin)



