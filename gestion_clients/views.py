<<<<<<< HEAD
from django.shortcuts import render, redirect
from django.contrib import messages  # Importer le module de messages
from .forms import ClientForm  # Assure-toi que le bon formulaire est importé
from .models import AppClient  # Ajoute cette ligne
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from django.db import IntegrityError
#from reportlab.lib.pagesizes import letter
#from reportlab.pdfgen import canvas
#from django.http import HttpResponse
#from reportlab.lib import colors
#from reportlab.lib.pagesizes import letter
#from reportlab.lib.styles import getSampleStyleSheet
#from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from .models import AppClient,Ticket  # Ajoute cette ligne
from django.templatetags.static import static
import os
from django.conf import settings

def ajouter_client(request):
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, "Le compte a été créé avec succès!")  # Ajoutez le message
                form = ClientForm()  # Réinitialisez le formulaire
            except IntegrityError:
                messages.error(request, "Une erreur d'intégrité s'est produite.")
        else:
            messages.error(request, "Veuillez corriger les erreurs dans le formulaire.")
            print(form.errors)  # Pour le débogage
    else:
        form = ClientForm()
    
    # Rendre la même page avec le message
    return render(request, 'gestion_clients/ajout_client.html', {'form': form})





from django.shortcuts import render
def accueil(request):
    return render(request, 'gestion_clients/acceuilC.html')
=======
from django.shortcuts import render, redirect
from django.contrib import messages  # Importer le module de messages
from .forms import ClientForm  # Assure-toi que le bon formulaire est importé
from .models import AppClient  # Ajoute cette ligne
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth.hashers import check_password
from django.db import IntegrityError
#from reportlab.lib.pagesizes import letter
#from reportlab.pdfgen import canvas
#from django.http import HttpResponse
#from reportlab.lib import colors
#from reportlab.lib.pagesizes import letter
#from reportlab.lib.styles import getSampleStyleSheet
#from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image
from .models import AppClient,Ticket  # Ajoute cette ligne
from django.templatetags.static import static
import os
from django.conf import settings

def ajouter_client(request):
    if request.method == 'POST':
        form = ClientForm(request.POST)
        if form.is_valid():
            try:
                form.save()
                messages.success(request, "Le compte a été créé avec succès!")  # Ajoutez le message
                form = ClientForm()  # Réinitialisez le formulaire
            except IntegrityError:
                messages.error(request, "Une erreur d'intégrité s'est produite.")
        else:
            messages.error(request, "Veuillez corriger les erreurs dans le formulaire.")
            print(form.errors)  # Pour le débogage
    else:
        form = ClientForm()
    
    # Rendre la même page avec le message
    return render(request, 'gestion_clients/ajout_client.html', {'form': form})





from django.shortcuts import render
def accueil(request):
    return render(request, 'gestion_clients/acceuilC.html')
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
