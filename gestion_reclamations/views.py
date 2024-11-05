from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import ReclamationForm
from .models import Reclamation
from django.contrib.admin.views.decorators import staff_member_required
from django.urls import reverse, reverse_lazy
from django.views.generic.edit import UpdateView

# Create your views here.

@login_required
def deposer_reclamation(request):
    if request.method == 'POST':
        form = ReclamationForm(request.POST)
        if form.is_valid():
            reclamation = form.save(commit=False)
            reclamation.client = request.user  
            reclamation.etat = Reclamation.EN_ATTENTE  
            reclamation.save()
            return redirect('reclamations_mes_reclamations')
    else:
        form = ReclamationForm()
    return render(request, 'gestion_reclamations/deposer_reclamation.html', {'form': form})



@login_required
def consulter_mes_reclamations(request):
    reclamations = Reclamation.objects.filter(client=request.user)
    return render(request, 'gestion_reclamations/mes_reclamations.html', {'reclamations': reclamations})



@staff_member_required  #pour limiter l'accès à l'administrateur
def consulter_toutes_reclamations(request):
    reclamations = Reclamation.objects.all()
    return render(request, 'gestion_reclamations/toutes_reclamations.html', {'reclamations': reclamations})

@login_required
def delete_reclamation(request, reclamation_id):
    reclamation = get_object_or_404(Reclamation, id=reclamation_id)
    reclamation.delete()
    return redirect(reverse('reclamations_list'))  # Redirige vers la liste des réclamations


class ReclamationUpdateView(UpdateView):
    model = Reclamation
    fields = ['type_reclamation', 'description']  # champs pour modifier
    template_name = 'gestion_reclamations/reclamation_form.html'  # Template pour le formulaire de modification
    success_url = reverse_lazy('reclamations-list')  

    def form_valid(self, form):
        form.instance.client = self.request.user
        return super().form_valid(form)