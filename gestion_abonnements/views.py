from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DeleteView, UpdateView
from django.shortcuts import get_object_or_404, redirect
from django.core.paginator import Paginator
from .models import *

# Create your views here.


class AbonnementListView(ListView):

    model = Abonnement

    template_name = "gestion_abonnements/index.html"

    context_object_name = "Subs"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        context["Annual_count"] = Abonnement.objects.filter(
            Confirmed=True, type_abonnement="annual"
        ).count()
        context["Mensuel_count"] = Abonnement.objects.filter(
            Confirmed=True, type_abonnement="mensuel"
        ).count()
        context["Etudiant_count"] = Abonnement.objects.filter(
            Confirmed=True, type_abonnement="etudiant"
        ).count()

        return context

    def get_queryset(self):
        return Abonnement.objects.filter(Confirmed=True).order_by("prix_abonnement")


class AbonnementDetailsView(DeleteView):

    model = Abonnement

    template_name = "gestion_abonnements/undindex.html"

    context_object_name = "Subscription"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        abo = self.get_object()

        other_abs = Abonnement.objects.exclude(id=abo.id)[:4]

        for abonnement in other_abs:

            title_parts = abonnement.title.split(" ", 1)

            abonnement.first_part = title_parts[0]
            abonnement.rest = title_parts[1]

        context["Other_abs"] = other_abs

        user = self.request.user
        context["Status"] = Achat.objects.filter(client=user, abonnement=abo).exists()

        return context


def AchatProcess(req, regis_id):
    user = req.user
    registration = get_object_or_404(Abonnement, id=regis_id)

    if not user.registrations.filter(id=registration.id).exists():

        reg = Achat.objects.create(client=user, abonnement=registration)
        reg.save()

    return redirect("list_registrations")


class PurchaseListView(ListView):
    model = Achat

    context_object_name = "Achats"

    template_name = "gestion_abonnements/purchases.html"

    def get_queryset(self):

        today = timezone.now()

        user = self.request.user

        achats = Achat.objects.filter(client=user).order_by("date_achat")

        for achat in achats:

            achat.du_expiration = achat.abonnement.duree_abonnement - (
                (today - achat.date_achat).days
            )

        return achats


class PurchaseDeleteView(DeleteView):
    model = Achat

    template_name = "gestion_abonnements/purchases.html"
    success_url = reverse_lazy("purchases")


def UpdatePurchase(request, achat_id):
    achat = get_object_or_404(Achat, id=achat_id)

    if request.method == "POST":

        renouvellement_auto = "renouvellement_auto" in request.POST
        achat.renouvellement_auto = renouvellement_auto
        achat.save()

    return redirect("purchases")
