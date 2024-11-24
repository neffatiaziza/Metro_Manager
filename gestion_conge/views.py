from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import CongeForm
from .models import Conge
from gestion_personnels.models import Personnel
from django.contrib.admin.views.decorators import staff_member_required
from django.urls import reverse, reverse_lazy
from django.views.generic.edit import UpdateView

# Submit a leave request
@login_required
def deposer_conge(request):
    if request.method == 'POST':
        form = CongeForm(request.POST)
        if form.is_valid():
            conge = form.save(commit=False)
            
            # Récupérer l'instance Personnel associée à l'utilisateur connecté
            try:
                personnel = Personnel.objects.get(appclient_ptr=request.user)
                conge.personnel = personnel  # Associer l'objet Personnel au congé
                conge.save()
                return redirect('conges_mes_conges')
            except Personnel.DoesNotExist:
                # Gérer le cas où l'utilisateur n'a pas de profil Personnel
                return redirect('ajouter_deposer')
    else:
        form = CongeForm()
    return render(request, 'gestion_conges/deposer_conge.html', {'form': form})

@login_required
def consulter_mes_conges(request):
    conges = Conge.objects.filter(personnel=request.user)
    return render(request, 'gestion_conges/mes_conges.html', {'conges': conges})

# View all leave requests (admin only)
@staff_member_required
def consulter_tous_conges(request):
    conges = Conge.objects.all()
    return render(request, 'gestion_conges/tous_conges.html', {'conges': conges})

# Delete a leave request
@login_required
def delete_conge(request, conge_id):
    conge = get_object_or_404(Conge, id=conge_id)
    conge.delete()
    return redirect(reverse('conges_list'))  # Adjust the URL name as necessary

# Update an existing leave request
class CongeUpdateView(UpdateView):
    model = Conge
    fields = ['type', 'duration', 'cause', 'description']  # Fields to modify
    template_name = 'gestion_conges/conge_form.html'  # Template for the update form
    success_url = reverse_lazy('conges-list')  # Adjust as necessary

    def form_valid(self, form):
        form.instance.personnel = self.request.user
        return super().form_valid(form)
