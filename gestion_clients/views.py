from django.shortcuts import render, redirect
from django.contrib import messages  # Importer le module de messages
from .forms import ClientForm  # Assure-toi que le bon formulaire est importé
from .models import AppClient  # Ajoute cette ligne
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from django.db import IntegrityError
from reportlab.lib import colors
from reportlab.pdfgen import canvas
from django.contrib.auth import login
from django.contrib import admin
from django.http import HttpResponse
from datetime import datetime
import matplotlib.pyplot as plt
from django.utils.timezone import now
from io import BytesIO
from datetime import timedelta
from django.db.models.functions import TruncDay
from django.db.models import Count
from .models import AppClient, Ticket  # Ajoute cette ligne
from reportlab.lib.pagesizes import letter
import os
from django.conf import settings
from django.shortcuts import render
import plotly.graph_objs as go
import json
import plotly
from django.contrib.admin.views.decorators import staff_member_required
from django.contrib.admin import site
from django.contrib.admin.views.main import ChangeList
from django.utils.translation import gettext_lazy as _
from django.db.models.functions import TruncDate
from django.utils import timezone


def ajouter_client(request):
    if request.method == "POST":
        form = ClientForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(
                    request, "Le compte a été créé avec succès!"
                )  # Ajout du message
                return render(
                    request,
                    "gestion_clients/ajout_client.html",
                    {"form": ClientForm(), "success": True},
                )
            except IntegrityError:
                messages.error(request, "Une erreur d'intégrité s'est produite.")
        else:
            messages.error(request, "Veuillez corriger les erreurs dans le formulaire.")
    else:
        form = ClientForm()

    return render(request, "gestion_clients/ajout_client.html", {"form": form})


from django.shortcuts import render


def accueil(request):
    return render(request, "gestion_clients/acceuilC.html")


def connecter(request):
    if request.method == "POST":
        email = request.POST["username"]
        password = request.POST["password"]

        # Essayer de récupérer l'utilisateur avec l'email
        try:
            client = AppClient.objects.get(email=email)
        except AppClient.DoesNotExist:
            messages.error(request, "Email incorrect.")  # Email non trouvé
            return render(request, "gestion_clients/connecter.html")

        # Authentifier l'utilisateur en utilisant le mot de passe haché
        if client.check_password(password):  # Vérifier si le mot de passe est correct
            # Connecter l'utilisateur en utilisant la session
            login(
                request, client
            )  # Utilise la fonction `login` de Django pour se connecter
            return redirect("client:ticket")  # Rediriger vers la page ticket.html
        else:
            messages.error(request, "Mot de passe incorrect.")  # Mot de passe incorrect

    return render(request, "gestion_clients/connecter.html")


def ticket(request):
    # Récupérer tous les points de départ et destination uniques depuis la base de données
    departs = Ticket.objects.values_list("depart", flat=True).distinct()
    destinations = Ticket.objects.values_list("destination", flat=True).distinct()

    context = {
        "departs": departs,
        "destinations": destinations,
    }

    return render(request, "gestion_clients/ticket.html", context)


def generate_pdf(request):
    # Récupérer les informations de départ et de destination
    depart = request.GET.get("depart")
    destination = request.GET.get("destination")
    today_date = datetime.today().strftime("%d/%m/%Y")  # Date actuelle

    # Recherche du ticket correspondant dans la base de données
    try:
        ticket = Ticket.objects.get(depart=depart, destination=destination)
        prix = ticket.prix
    except Ticket.DoesNotExist:
        prix = "Prix non défini"

    # Préparer la réponse HTTP
    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = 'attachment; filename="ticket.pdf"'

    # Initialiser le document PDF
    p = canvas.Canvas(response, pagesize=letter)
    width, height = letter

    # Couleur et style principaux - Couleurs élégantes (rose et gris)
    p.setFillColor(colors.HexColor("#E91E63"))  # Rose
    p.setStrokeColor(colors.HexColor("#9E9E9E"))  # Gris

    # Cadre principal
    p.roundRect(50, 250, width - 100, 450, radius=20, fill=True, stroke=False)

    # Texte en haut : Titre
    p.setFillColor(colors.HexColor("#FFFFFF"))
    p.setFont("Times-Bold", 20)
    p.drawString(70, 660, "TICKET DE TRANSPORT")
    p.setFont("Courier-Bold", 10)
    p.drawString(70, 645, f"Date: {today_date}")

    # Ajouter une bande colorée pour la distinction des sections
    p.setFillColor(colors.HexColor("#9E9E9E"))  # Gris pour la barre
    p.rect(60, 600, width - 120, 30, fill=True, stroke=False)
    p.setFillColor(colors.HexColor("#FFFFFF"))
    p.setFont("Times-Bold", 12)
    p.drawString(70, 610, "Informations sur le ticket")

    # Afficher les détails du ticket
    p.setFillColor(colors.HexColor("#F1F1F1"))  # Gris clair pour la section principale
    p.rect(60, 300, width - 120, 290, fill=True, stroke=False)
    p.setFillColor(colors.black)
    p.setFont("Courier", 14)
    p.drawString(80, 570, f"Départ : {depart}")
    p.drawString(80, 540, f"Destination : {destination}")
    p.drawString(80, 510, f"Prix : {prix} TND")
    p.drawString(80, 480, f"Date d'émission : {today_date}")

    # Ajouter un message de remerciement
    p.setFont("Times-BoldItalic", 12)
    p.drawString(80, 430, "Merci d'avoir choisi notre service !")
    p.drawString(80, 410, "Contact:  insightsbuilders@gmail.com |  +216 75 001 200")

    # Ajouter le slogan
    p.setFont("Times-BoldItalic", 12)
    p.drawString(80, 280, "Le métro à portée de main !")

    # Finalisation et sauvegarde du PDF
    p.showPage()
    p.save()
    return response


@staff_member_required
def get_clients_per_day_chart(self, request, clients):
    # Récupérer les filtres de date
    date_filter = request.GET.get("date_created__gte")  # Date de début
    end_date_filter = request.GET.get("date_created__lte")  # Date de fin

    # Définir la plage de dates en fonction des filtres ou par défaut
    if date_filter and end_date_filter:
        start_date = datetime.strptime(date_filter, "%Y-%m-%d")
        end_date = datetime.strptime(end_date_filter, "%Y-%m-%d")
    else:
        today = timezone.now().date()
        start_date = today - timedelta(days=6)  # Par défaut, les 7 derniers jours
        end_date = today

    # Filtrer les clients par date
    filtered_clients = clients.filter(
        date_created__date__gte=start_date, date_created__date__lte=end_date
    )

    # Obtenir les données pour le graphique
    date_range = [
        start_date + timedelta(days=i) for i in range((end_date - start_date).days + 1)
    ]
    clients_count = {
        date.strftime("%Y-%m-%d"): filtered_clients.filter(
            date_created__date=date
        ).count()
        for date in date_range
    }

    # Générer le graphique avec Plotly
    trace = go.Bar(
        x=list(clients_count.keys()),
        y=list(clients_count.values()),
        name="Clients ajoutés par jour",
        marker=dict(color="rgb(99, 110, 250)"),
    )
    layout = go.Layout(
        title="Clients ajoutés :",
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
