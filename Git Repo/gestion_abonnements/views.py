from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView ,DeleteView
from .models import *

# Create your views here.

class AbonnementListView(ListView) :

    model = Abonnement

    template_name = 'gestion_abonnements/index.html'

    context_object_name = 'Subs'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
    
        context['Annual_count'] = Abonnement.objects.filter(Confirmed=True,type_abonnement="annual").count()
        context['Mensuel_count'] = Abonnement.objects.filter(Confirmed=True,type_abonnement="mensuel").count()
        context['Etudiant_count'] = Abonnement.objects.filter(Confirmed=True,type_abonnement="etudiant").count()
        
        return context

    def get_queryset(self):
        return Abonnement.objects.filter(Confirmed=True).order_by('prix_abonnement')
    
class AbonnementDetailsView(DeleteView) :
    
    model = Abonnement

    template_name = 'gestion_abonnements/undindex.html'

    context_object_name = 'Subscription'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        abo = self.get_object()

        context['Other_abs'] = Abonnement.objects.exclude(id=abo.id)[:4]
        
        return context






