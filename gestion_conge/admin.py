from django.contrib import admin
from django.db.models import Count
from django.db.models.functions import TruncMonth
from .models import Conge


class CongeAdmin(admin.ModelAdmin):
    list_display = ("personnel", "date_conge", "type_conge", "duree", "status")
    list_filter = ("type_conge", "status", "date_conge")
    search_fields = ("personnel__name", "type_conge")

    def total_days(self, obj):
        return obj.duree

    total_days.short_description = "Durée Totale"

    def get_queryset(self, request):
        queryset = super().get_queryset(request)
        # Utilisation de annotate pour ajouter des informations sans perturber le queryset original
        queryset = queryset.annotate(month=TruncMonth("date_conge"))
        return queryset

    def changelist_view(self, request, extra_context=None):
        extra_context = extra_context or {}
        qs = self.get_queryset(request)
        stats = (
            qs.values("type_conge")
            .annotate(total=Count("type_conge"))
            .order_by("-total")
        )
        extra_context["stats"] = stats
        return super().changelist_view(request, extra_context=extra_context)

    # Actions personnalisées
    @admin.action(description="Approuver les congés sélectionnés")
    def approuver_conge(self, request, queryset):
        queryset.update(status="APPROUVE")
        self.message_user(request, f"{queryset.count()} congé(s) approuvé(s).")

    @admin.action(description="Rejeter les congés sélectionnés")
    def rejeter_conge(self, request, queryset):
        queryset.update(status="REJETE")
        self.message_user(request, f"{queryset.count()} congé(s) rejeté(s).")

    actions = ["approuver_conge", "rejeter_conge"]


admin.site.register(Conge, CongeAdmin)
