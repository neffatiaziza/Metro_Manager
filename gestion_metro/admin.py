# gestion_metro/admin_views.py

from django.contrib import admin
from django.http import HttpResponse
import matplotlib.pyplot as plt
from io import BytesIO
from .models import Metro, Rating
from django.db.models import Count


class MetroAdmin(admin.ModelAdmin):
    search_fields = ["numero_metro"]
    list_display = (
        "numero_metro",
        "etat",
        "day",
        "time",
        "departure_station",
        "arrival_station",
        "message",
        "image",
    )
    list_filter = ["etat", "departure_station", "arrival_station"]
    list_editable = (
        "message",
        "day",
        "time",
    )
    list_per_page = 4

    fieldsets = (
        (
            "Metro Information",
            {
                "fields": (
                    "numero_metro",
                    "departure_station",
                    "arrival_station",
                    "etat",
                )
            },
        ),
        ("Schedule and Message", {"fields": ("day", "time", "message", "image")}),
    )

    actions = ["mark_as_fonctionnel", "mark_as_non_fonctionnel"]


from django.contrib import admin
from .models import Metro


class MetroAdmin(admin.ModelAdmin):
    search_fields = [
        "numero_metro",
    ]
    list_display = (
        "numero_metro",
        "etat",
        "day",
        "time",
        "departure_station",
        "arrival_station",
        "message",
        "image",
    )
    list_filter = ["etat", "departure_station", "arrival_station"]
    list_editable = (
        "message",
        "day",
        "time",
    )
    list_per_page = 4

    fieldsets = (
        (
            "Metro Information",
            {
                "fields": (
                    "numero_metro",
                    "departure_station",
                    "arrival_station",
                    "etat",
                )
            },
        ),
        ("Schedule and Message", {"fields": ("day", "time", "message", "image")}),
    )
    actions = ["mark_as_fonctionnel", "mark_as_non_fonctionnel"]

    def mark_as_fonctionnel(self, request, queryset):
        queryset.update(etat="Fonctionnel")

    mark_as_fonctionnel.short_description = "Mark selected metros as Fonctionnel"

    def mark_as_non_fonctionnel(self, request, queryset):
        queryset.update(etat="Non-Fonctionnel")

    mark_as_non_fonctionnel.short_description = (
        "Mark selected metros as Non-Fonctionnel"
    )

    # Ajouter une méthode pour afficher le graphique
    def get_graph(self, request):
        # Récupérer les données de métro
        metro_stats = Metro.objects.values("etat").annotate(count=Count("etat"))

        # Extraire les données pour le graphique
        etats = [stat["etat"] for stat in metro_stats]
        counts = [stat["count"] for stat in metro_stats]

        # Créer un graphique avec Matplotlib
        fig, ax = plt.subplots()
        ax.bar(etats, counts, color=["blue", "red"])
        ax.set_title("Statistiques des Métros selon leur état")
        ax.set_xlabel("État")
        ax.set_ylabel("Nombre de Métros")

        # Sauvegarder l'image dans une réponse HTTP
        response = HttpResponse(content_type="image/png")
        plt.savefig(response, format="png")
        return response

    # Ajouter une action dans l'admin pour afficher le graphique
    def changelist_view(self, request, extra_context=None):
        extra_context = extra_context or {}
        extra_context["graph_url"] = "/admin/metros/graph/"
        return super().changelist_view(request, extra_context=extra_context)

    # Enregistrer l'URL du graphique
    def get_urls(self):
        from django.urls import path

        urls = super().get_urls()
        custom_urls = [
            path(
                "graph/", self.admin_site.admin_view(self.get_graph), name="metro-graph"
            ),
        ]
        return custom_urls + urls

    change_list_template = "admin/statistics.html"


admin.site.register(Metro, MetroAdmin)


class RatingAdmin(admin.ModelAdmin):

    pass


admin.site.register(Rating, RatingAdmin)
