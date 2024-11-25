from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import CongeForm
from .models import Conge
from gestion_personnels.models import Personnel
from django.contrib.admin.views.decorators import staff_member_required
from django.urls import reverse, reverse_lazy
from django.views.generic.edit import UpdateView
from django.http import HttpResponse
from reportlab.pdfgen import canvas
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from django.contrib import messages

from django.db.models import Q  # Assure-toi que cela est bien importé


# Submit a leave request
"""@login_required
def deposer_conge(request):
    if request.method == 'POST':
        form = CongeForm(request.POST)
        if form.is_valid():
            conge = form.save(commit=False)
            
            # Récupérer l'instance Personnel associée à l'utilisateur connecté
            try:
                personnel = Personnel.objects.get(appclient_ptr=request.user)
                conge.personnel = personnel  # Associer l'objet Personnel au congé
                conge.status = 'EN_ATTENTE'
                conge.date_validation = None  # Si aucune validation n'a été effectuée
                conge.save()
                return redirect('conges_mes_conges')
            except Personnel.DoesNotExist:
                # Gérer le cas où l'utilisateur n'a pas de profil Personnel
                return redirect('ajouter_deposer')
    else:
        form = CongeForm()
    return render(request, 'gestion_conges/deposer_conge.html', {'form': form})"""


@login_required
def deposer_conge(request):
    if request.method == "POST":
        form = CongeForm(request.POST)
        if form.is_valid():
            conge = form.save(commit=False)
            try:
                # Récupérer l'objet Personnel associé à l'utilisateur connecté
                personnel = request.user.personnel
                conge.personnel = personnel  # Associer l'objet Personnel au congé

                # Définir les valeurs par défaut pour status et date_validation
                conge.status = "EN_ATTENTE"
                conge.date_validation = None

                conge.save()
                # Ajouter un message de succès
                messages.success(
                    request, "Votre demande de congé a été soumise avec succès."
                )
                return redirect("conges_mes_conges")
            except Personnel.DoesNotExist:
                # Ajouter un message d'erreur global si le profil Personnel est manquant
                form.add_error(
                    None, "Aucun profil Personnel n'est associé à cet utilisateur."
                )
    else:
        form = CongeForm()
    return render(request, "gestion_conges/deposer_conge.html", {"form": form})


from django.db.models import Q  # Déjà importé


@login_required
def consulter_mes_conges(request):
    query = request.GET.get("q", "")  # Récupère le terme recherché depuis l'URL
    conges = Conge.objects.filter(personnel=request.user.personnel)  # Filtre de base

    if query:
        # Recherche dans plusieurs champs
        conges = conges.filter(
            Q(type_conge__icontains=query)
            | Q(cause__icontains=query)
            | Q(description__icontains=query)
            | Q(status__icontains=query)
        )

    return render(
        request, "gestion_conges/mes_conges.html", {"conges": conges, "query": query}
    )


# View all leave requests (admin only)
@staff_member_required
def consulter_tous_conges(request):
    conges = Conge.objects.all()
    return render(request, "gestion_conges/tous_conges.html", {"conges": conges})


# Delete a leave request
@login_required
def delete_conge(request, conge_id):
    conge = get_object_or_404(Conge, id=conge_id)
    conge.delete()
    return redirect(reverse("conges_list"))  # Adjust the URL name as necessary


# Update an existing leave request
class CongeUpdateView(UpdateView):
    model = Conge
    fields = ["type", "duration", "cause", "description"]  # Fields to modify
    template_name = "gestion_conges/conge_form.html"  # Template for the update form
    success_url = reverse_lazy("conges-list")  # Adjust as necessary

    def form_valid(self, form):
        form.instance.personnel = self.request.user
        return super().form_valid(form)


@login_required
def generer_attestation_pdf(request, conge_id):
    conge = get_object_or_404(Conge, id=conge_id)

    # Verify if the leave is approved or rejected
    if conge.status not in ["APPROUVE", "REJETE"]:
        return HttpResponse(
            "L'attestation ne peut être générée que pour les congés approuvés ou rejetés.",
            status=403,
        )

    # Create the PDF response
    response = HttpResponse(content_type="application/pdf")
    response["Content-Disposition"] = (
        f'inline; filename="attestation_conge_{conge.id}.pdf"'
    )

    # Generate the PDF
    p = canvas.Canvas(response)
    p.setFont("Helvetica-Bold", 16)
    p.drawString(100, 800, "Attestation de Congé")
    p.setFont("Helvetica", 12)

    # Add the leave details
    p.drawString(100, 760, f"Nom du personnel : {conge.personnel}")
    p.drawString(100, 740, f"Date de congé : {conge.date_conge}")
    p.drawString(100, 720, f"Type de congé : {conge.get_type_conge_display()}")
    p.drawString(100, 700, f"Durée : {conge.duree} jours")
    p.drawString(100, 680, f"Statut : {conge.get_status_display()}")
    if conge.cause:
        p.drawString(100, 660, f"Cause : {conge.cause}")
    if conge.description:
        p.drawString(100, 640, f"Description : {conge.description}")

    # Add a note based on the status
    if conge.status == "APPROUVE":
        p.setFont("Helvetica-Bold", 12)
        p.drawString(100, 600, "Votre congé a été approuvé. Bon repos !")
    elif conge.status == "REJETE":
        p.setFont("Helvetica-Bold", 12)
        p.drawString(
            100, 600, "Votre congé a été rejeté. Veuillez contacter votre manager."
        )

    # Finalize the PDF
    p.showPage()
    p.save()

    return response
