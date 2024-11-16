from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ReclamationForm
from .models import Reclamation
from django.contrib.admin.views.decorators import staff_member_required
from django.urls import reverse, reverse_lazy
from django.views.generic.edit import UpdateView
from django.db import IntegrityError
from django.core.mail import send_mail
from django.utils import timezone
from django.contrib import messages


@login_required(login_url="login")  # Nécessite que l'utilisateur soit connecté
def deposer_reclamation(request):
    if request.method == "POST":  # Si la requête est un POST (soumission de formulaire)
        form = ReclamationForm(
            request.POST, request.FILES
        )  # Créer le formulaire avec les données envoyées
        photo = request.FILES.get("photo")  # Récupérer l'image envoyée (si présente)

        if form.is_valid():  # Si le formulaire est valide
            try:
                reclamation = form.save(
                    commit=False
                )  # Ne pas encore sauvegarder dans la base de données
                reclamation.client = (
                    request.user
                )  # Associer la réclamation à l'utilisateur connecté
                reclamation.date_reclamation = (
                    timezone.now()
                )  # Enregistrer la date de la réclamation

                # Sauvegarder la photo si elle est présente dans le formulaire
                if photo:
                    reclamation.photo = photo

                # Sauvegarder la réclamation dans la base de données
                reclamation.save()

                # Afficher un message de succès
                messages.success(
                    request, "Votre réclamation a été déposée avec succès !"
                )
                form = ReclamationForm()  # Réinitialiser le formulaire après soumission

            except IntegrityError:
                messages.error(
                    request,
                    "Une erreur d'intégrité s'est produite lors de la création de la réclamation.",
                )
        else:
            messages.error(request, "Veuillez corriger les erreurs dans le formulaire.")
            print(form.errors)  # Afficher les erreurs pour déboguer

    else:
        form = ReclamationForm()  # Créer un formulaire vide si c'est une requête GET

    return render(
        request,
        "gestion_reclamations/deposer_reclamation.html",
        {"form": form, "register_header": "active"},
    )


@login_required
def consulter_mes_reclamations(request):
    reclamations = Reclamation.objects.filter(
        client=request.user
    )  # Récupérer les réclamations de l'utilisateur connecté
    return render(
        request,
        "gestion_reclamations/mes_reclamations.html",
        {"reclamations": reclamations},
    )


@login_required
def delete_reclamation(request, reclamation_id):
    reclamation = get_object_or_404(Reclamation, id=reclamation_id)
    reclamation.delete()  # Supprimer la réclamation
    return redirect(
        reverse("reclamations_mes_reclamations")
    )  # Redirige vers la liste des réclamations


# class ReclamationUpdateView(UpdateView):
#     model = Reclamation
#     fields = ['type_reclamation', 'description', 'reponse', 'photo']
#     template_name = 'gestion_reclamations/reclamation_form.html'

#     # Utilisation de reverse_lazy pour la redirection après la mise à jour
#     success_url = reverse_lazy('reclamations_mes_reclamations')  # Rediriger vers la liste des réclamations après mise à jour

#     def get_object(self, queryset=None):
#         # Récupérer l'instance de réclamation à modifier en fonction de l'ID
#         reclamation_id = self.kwargs.get('pk')  # Récupère l'ID de la réclamation depuis les URL params
#         reclamation = get_object_or_404(Reclamation, pk=reclamation_id)  # Récupère la réclamation ou lève une 404 si non trouvée
#         return reclamation

#     def form_valid(self, form):
#         # Associer la réclamation à l'utilisateur connecté
#         form.instance.client = self.request.user

#         # Vérifier si une photo a été envoyée et la sauvegarder
#         if 'photo' in self.request.FILES:
#             form.instance.photo = self.request.FILES['photo']

#         # Sauvegarder la réclamation dans la base de données
#         response = super().form_valid(form)

#         # Afficher un message de succès
#         messages.success(self.request, "Votre réclamation a été mise à jour avec succès.")

#         # Vérification de la redirection
#         print("Redirection vers success_url : ", self.success_url)

#         return redirect(self.success_url)


def modifier_reclamation(request, pk):
    reclamation = get_object_or_404(Reclamation, pk=pk)  # Récupère l'instance existante
    if request.method == "POST":
        form = ReclamationForm(request.POST, request.FILES, instance=reclamation)
        if form.is_valid():
            form.save()
            messages.success(
                request, "Votre réclamation a été mise à jour avec succès."
            )
            return redirect("reclamations_mes_reclamations")
    else:
        form = ReclamationForm(instance=reclamation)

    return render(
        request,
        "gestion_reclamations/reclamation_form.html",
        {"form": form, "reclamation": reclamation},
    )
