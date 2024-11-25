from django.shortcuts import render
from .models import Station
from django.views.generic import ListView
from .models import Station
from .models import StationHistory
from django.http import HttpResponse
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from django.http import JsonResponse
from reportlab.lib import colors
class StationListView(ListView):
    model = Station
    template_name = 'gestion_des_stations/list_stations.html'  
    context_object_name = 'stations' 

    def get_queryset(self):
        queryset = super().get_queryset()

        # Filtrer par localisation si un paramètre 'emplacement' est fourni dans l'URL
        emplacement = self.request.GET.get('emplacement')  # Utilisez 'emplacement' ici
        if emplacement:
            queryset = queryset.filter(emplacement__icontains=emplacement)  # 'emplacement' est l'attribut du modèle

        return queryset       

def view_station_history(request):
    history = StationHistory.objects.all().order_by('-modification_date')
    return render(request, 'gestion_des_stations/station_history.html', {'history': history})


def format_previous_data(data):
    if isinstance(data, dict):
        return ', '.join([f"{key}: {value}" for key, value in data.items()])
    return str(data)  # Si ce n'est pas un dictionnaire, on le convertit simplement en chaîne


def export_station_history_to_pdf(request):
    # Récupérer l'historique des stations
    history_entries = StationHistory.objects.all()

    # Créer la réponse HTTP pour un fichier PDF
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="historique_stations.pdf"'

    # Créer le PDF avec ReportLab
    c = canvas.Canvas(response, pagesize=letter)

    # Ajouter un titre centré au PDF
    title = "Historique des Modifications des Stations"
    title_width = c.stringWidth(title, "Helvetica-Bold", 16)  # Calculer la largeur du titre
    c.setFont("Helvetica-Bold", 16)
    c.drawString((letter[0] - title_width) / 2, 750, title)  # Centrer le titre

    # Ajouter les en-têtes de la table avec alignement
    y_position = 730
    c.setFont("Helvetica-Bold", 10)

    # En-têtes du tableau
    headers = ["Nom de la station", "Action", "Modifié par", "Date de modification"]
    column_positions = [100, 200, 250, 350]
    
    # Couleur de fond pour les en-têtes
    c.setFillColor(colors.grey)
    c.rect(99, y_position - 5, 400, 20, fill=1)  # Fond gris pour l'en-tête
    c.setFillColor(colors.black)
    
    for i, header in enumerate(headers):
        c.drawString(column_positions[i] + 5, y_position, header)  # Espace après chaque en-tête

    # Dessiner les bordures de la table
    c.setStrokeColorRGB(0, 0, 0)  # Couleur des bordures (noir)
    c.setLineWidth(0.5)

    # Ajouter une ligne horizontale sous les en-têtes
    c.line(100, y_position - 5, 500, y_position - 5)

    # Ajouter les lignes de l'historique avec couleurs alternées
    y_position -= 20
    c.setFont("Helvetica", 10)  # Passer à une police normale pour les données

    line_count = 0  # Pour alterner la couleur des lignes

    for entry in history_entries:
        if line_count % 2 == 0:
            # Lignes paires - fond gris clair
            c.setFillColor(colors.whitesmoke)  # Gris très clair
        else:
            # Lignes impaires - fond blanc
            c.setFillColor(colors.white)

        # Dessiner les cellules du tableau
        c.rect(99, y_position - 5, 400, 20, fill=1)  # Fond de ligne
        c.setFillColor(colors.black)  # Remettre la couleur noire pour le texte

        c.drawString(100, y_position, entry.station.nom_station)
        c.drawString(200, y_position, entry.action)
        c.drawString(250, y_position, str(entry.modified_by))  # Affiche l'utilisateur
        c.drawString(330, y_position, str(entry.modification_date))

        # Ajouter une ligne horizontale après chaque entrée
        c.line(100, y_position - 5, 500, y_position - 5)

        y_position -= 20
        line_count += 1

        if y_position < 100:  # Nouvelle page si le bas de la page est atteint
            c.showPage()
            y_position = 750

    # Sauvegarder le PDF
    c.showPage()
    c.save()

    return response

def station_data(request):
    stations = Station.objects.all()
    data = [
        {
            "nom_station": station.nom_station,
            "latitude": station.latitude,
            "longitude": station.longitude,
            "status": station.status,
            "type": station.type
        }
        for station in stations
    ]
    return JsonResponse(data, safe=False)

def station_map(request):
    return render(request, 'gestion_des_stations/map.html')