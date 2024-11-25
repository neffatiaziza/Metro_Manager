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
        ("Schedule and Message", {"fields": ("day", "time", "message")}),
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


admin.site.register(Metro, MetroAdmin)
