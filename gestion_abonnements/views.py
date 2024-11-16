from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DeleteView, UpdateView
from django.shortcuts import get_object_or_404, redirect
from django.core.paginator import Paginator
from .models import *
from django.core.mail import send_mail
from django.conf import settings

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


# Mailing


def SendMailVerif(reg, user):

    end_date = reg.date_achat.date() + timedelta(days=reg.abonnement.duree_abonnement)

    subject = "Thank You for Subscribing to Metro Service"
    message = f"""
    Dear {user.first_name},

    We are thrilled to welcome you to Metro Service! Thank you for choosing our service for your daily commuting needs. Your subscription is now active, and we are committed to ensuring your journey is smooth, reliable, and convenient.

    Subscription Details:
    - Plan Type: {reg.abonnement.type_abonnement}
    - Start Date: {reg.date_achat.date()}
    - End Date: {end_date}

    What to Expect:
    1. Seamless Travel: Enjoy unlimited access to our metro services during your subscription period.
    2. Exclusive Benefits: Stay tuned for exclusive offers and priority updates.
    3. Support at Your Fingertips: Our customer service team is available 24/7 to assist with any inquiries or issues. You can reach us at support@metroapp.com or +123 456 7890.

    We value your trust in us and are continuously working to improve your travel experience. If you have any feedback or suggestions, we would love to hear from you.

    Thank you for being part of the Metro Service community. We look forward to serving you!

    Best regards,  
    Metro Service Team  
    support@metroapp.com | +123 456 7890  
    [Your Metro App Link]
    """
    try:
        send_mail(subject, message, settings.EMAIL_HOST_USER, [user.email])
    except Exception as e:
        print(f"Error sending email: {e}")


def AchatProcess(request, regis_id):

    user = request.user

    registration = get_object_or_404(Abonnement, id=regis_id)

    if not user.registrations.filter(id=registration.id).exists():

        reg = Achat.objects.create(client=user, abonnement=registration)
        SendMailVerif(reg, user)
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
