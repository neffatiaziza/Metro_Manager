# import matplotlib #tnahi fazet boucle infini
# matplotlib.use('Agg')
from django.contrib import admin
from .models import AppClient
from .models import Ticket
from datetime import datetime

# Register your models here.
from .models import Ticket
from django.utils.timezone import now
from datetime import timedelta
from django.db.models import Count
from io import BytesIO
from django.http import HttpResponse

# import matplotlib.pyplot as plt
from django.urls import reverse
from django.db.models.functions import TruncDay
from django.urls import path
import base64
from django.utils.safestring import mark_safe
from django.contrib.admin import DateFieldListFilter
from django.contrib.admin import DateFieldListFilter
from django.utils.dateparse import parse_datetime
from django.utils import timezone
from collections import defaultdict
import plotly.graph_objs as go
import plotly.io as pio
from django.db.models.functions import TruncDate
import json
from django.forms import modelformset_factory
from django.shortcuts import render
import plotly


# list_display = ('username','first_name', 'last_name', 'email', 'phone', 'password','adress','date_of_birth','date_created')
class CustomDateFilter(admin.SimpleListFilter):
    title = "Filtrer par date"
    parameter_name = "date_filter"

    def lookups(self, request, model_admin):
        return (
            ("today", "Aujourd'hui"),
            ("past_7_days", "7 derniers jours"),
            ("none", "Aucun filtre"),
        )

    def queryset(self, request, queryset):
        date_filter = self.value()
        if date_filter == "today":
            return queryset.filter(date_created__date=timezone.now())
        elif date_filter == "past_7_days":
            date_7_days_ago = timezone.now() - timedelta(days=7)
            return queryset.filter(date_created__date__gte=date_7_days_ago)
        return queryset


@admin.register(AppClient)
class ClientAdmin(admin.ModelAdmin):
    list_display = (
        "username",
        "first_name",
        "last_name",
        "email",
        "date_of_birth",
        "phone",
        "date_created",
    )
    list_filter = (
        CustomDateFilter,
    )  # Supprimez 'date_created' et laissez juste le filtre personnalisé
    search_fields = ("username", "first_name", "last_name", "email")

    def changelist_view(self, request, extra_context=None):
        date_filter = request.GET.get("date_filter", "none")

        # Gestion du filtre par date
        if date_filter == "today":
            clients = AppClient.objects.filter(date_created__date=timezone.now().date())
        elif date_filter == "past_7_days":
            date_7_days_ago = timezone.now().date() - timedelta(days=7)
            clients = AppClient.objects.filter(date_created__date__gte=date_7_days_ago)
        else:
            clients = AppClient.objects.all()

        extra_context = extra_context or {}
        extra_context["clients"] = clients
        extra_context["date_filter"] = date_filter  # Passer le filtre pour l'URL
        extra_context["clients_chart"] = self.get_clients_per_day_chart(
            request, clients
        )  # Garder cette fonction pour le graphique

        return super().changelist_view(request, extra_context=extra_context)

    def get_clients_per_day_chart(self, request, clients):
        date_filter = request.GET.get("date_filter", None)
        if date_filter == "today":
            start_date = timezone.now().date()
            end_date = start_date
        elif date_filter == "past_7_days":
            start_date = timezone.now().date() - timedelta(days=7)
            end_date = timezone.now().date()
        else:
            today = timezone.now().date()
            start_date = today - timedelta(days=6)
            end_date = today

        # Filtrer les clients pour la plage de dates
        filtered_clients = clients.filter(
            date_created__date__gte=start_date, date_created__date__lte=end_date
        )

        # Générer le graphique
        date_range = [
            start_date + timedelta(days=i)
            for i in range((end_date - start_date).days + 1)
        ]
        clients_count = {
            date.strftime("%Y-%m-%d"): filtered_clients.filter(
                date_created__date=date
            ).count()
            for date in date_range
        }

        trace = go.Bar(
            x=list(clients_count.keys()),
            y=list(clients_count.values()),
            name="Clients ajoutés par jour",
            marker=dict(color="rgb(99, 110, 250)"),
        )
        layout = go.Layout(
            xaxis=dict(title="Date"),
            yaxis=dict(title="Nombre de clients ajoutés"),
            template="plotly_white",
            width=1200,
            height=700,
            margin=dict(l=50, r=50, b=50, t=50),  # Marges personnalisées
        )

        return json.dumps(
            {"data": [trace], "layout": layout}, cls=plotly.utils.PlotlyJSONEncoder
        )


# Classe Admin pour Ticket
@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("depart", "destination", "prix")
