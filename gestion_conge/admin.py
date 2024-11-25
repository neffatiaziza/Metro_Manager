from django.contrib import admin
from .models import Conge
from gestion_personnels.models import Personnel


class CongeAdmin(admin.ModelAdmin):
    list_display = ("personnel", "date_conge", "type_conge", "duree", "cause")
    list_filter = ("type_conge", "date_conge")
    search_fields = (
        "personnel__appclient_ptr__username",
        "type_conge",
        "cause",
        "description",
    )  # assuming Personnel has a relation to AppClient or User
    ordering = ["-date_conge"]

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.select_related(
            "personnel"
        )  # optimize query to include personnel details


admin.site.register(Conge, CongeAdmin)
