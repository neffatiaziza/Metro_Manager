from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView ,DeleteView ,DetailView
from django.shortcuts import get_object_or_404, redirect
from django.core.paginator import Paginator
from .models import *
from django.core.mail import send_mail
from django.conf import settings
from django.db.models import Q
from  math import floor 

# Create your views here.

class AbonnementListView(ListView) :

    model = Abonnement

    template_name = 'gestion_abonnements/index.html'

    context_object_name = 'Subs'

    paginate_by = 3

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
    
        context['Annual_count'] = Abonnement.objects.filter(Confirmed=True,type_abonnement="annual").count()
        context['Mensuel_count'] = Abonnement.objects.filter(Confirmed=True,type_abonnement="mensuel").count()
        context['Etudiant_count'] = Abonnement.objects.filter(Confirmed=True,type_abonnement="etudiant").count()
        ratings_pref = Rating.objects.all()[:8]
        for rating in ratings_pref :
            rating.rates = range(rating.rate)
        
        context['Ratings'] = ratings_pref
        
        return context

    def get_queryset(self):
        return Abonnement.objects.filter(Confirmed=True).order_by('prix_abonnement')
    
class AbonnementDetailsView(DetailView) :
    
    model = Abonnement

    template_name = 'gestion_abonnements/undindex.html'

    context_object_name = 'Subscription'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        abo = self.get_object()

        other_abs = Abonnement.objects.exclude(id=abo.id)[:4] 

        for abonnement in other_abs:

            title_parts = abonnement.title.split(' ', 1)

            abonnement.first_part = title_parts[0]
            abonnement.rest = title_parts[1] 

        
        context['Other_abs'] = other_abs


        user = self.request.user
        context['Status'] = Achat.objects.filter(client=user ,abonnement=abo).exists()
 
        Ratings = Rating.objects.filter(abonnement=abo)
        rate_value = 0
        for rate in Ratings :
            rate_value += rate.rate
        n_rates = Rating.objects.filter(abonnement=abo).count()

        if n_rates :
            context['Crate'] = True
            
            average_rating = rate_value / n_rates

            if average_rating % 1 != 0:
                context['add_half'] = True
            else:
                context['add_half'] = False

            context['rating'] = range(floor(average_rating))

        else :
            context['Crate'] = False
            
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
    http://127.0.0.1:8000
    """
    try:
        send_mail(subject, message, settings.EMAIL_HOST_USER, [user.email])
    except Exception as e:
        print(f"Error sending email: {e}")




    
def AchatProcess(request ,regis_id) :
    
    
    print(regis_id)
    user=request.user
    
    registration = get_object_or_404(Abonnement, id=regis_id)

    if not user.registrations.filter(id=registration.id).exists():
        
        reg = Achat.objects.create(client=user,abonnement=registration)

        SendMailVerif(reg ,user)
        reg.save()
    
    return redirect('detail_registrations' , registration.id)

class PurchaseListView(ListView):
    model = Achat

    context_object_name = 'Achats'

    paginate_by = 2

    template_name = 'gestion_abonnements/purchases.html'

    def get_queryset(self):

        today = timezone.now()

        user = self.request.user

        achats = Achat.objects.filter(client=user).order_by('date_achat')

        for achat in achats :

            achat.du_expiration = achat.abonnement.duree_abonnement - ( ( today - achat.date_achat ).days )

        return achats


class PurchaseDeleteView(DeleteView):
    model = Achat

    template_name = 'gestion_abonnements/purchases.html'
    success_url = reverse_lazy('purchases')



def UpdatePurchase(request, achat_id):
    achat = get_object_or_404(Achat, id=achat_id)

    if request.method == 'POST':
        
        renouvellement_auto = 'renouvellement_auto' in request.POST
        achat.renouvellement_auto = renouvellement_auto
        achat.save()

    return redirect('purchases')


def RateProcess(request, reg_id):
    abonnement = get_object_or_404(Abonnement, id=reg_id)

    if request.method == 'POST':
        
        rate = request.POST.get('rating') 
        description = request.POST.get('description')

        Rating.objects.create(
            client=request.user, 
            abonnement=abonnement,
            description=description,
            rate=rate
        )

    return redirect('detail_registrations' ,reg_id)


def FilterAbonnements(request):
    search_at = request.POST.get('type_abonnement', '')  
    search_opd = request.POST.get('order_by', 'prix_abonnement') 
    search_odpd = request.POST.get('order_direction', '') 
    search_atl = request.POST.get('Filter', '') 

    print(f'{search_at} ,{search_opd} ,{search_odpd} ,{search_atl}')

    Abo = Abonnement.objects.all()

    if search_at or search_atl:
        Abo = Abo.filter(
            Q(type_abonnement__icontains=search_at) ,
            Q(title__icontains=search_atl)
        )

    if search_opd:
        if search_odpd == 'desc':
            Abo = Abo.order_by(f'-{search_opd}')  
        else:
            Abo = Abo.order_by(search_opd) 

    return render(request, 'gestion_abonnements/index.html', {'Subs': Abo})

 






    










