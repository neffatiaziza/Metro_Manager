from django.urls import path
from .views import *  

urlpatterns = [
    path('list/',AbonnementListView.as_view(),name='list_registrations') ,
    path('details/<int:pk>',AbonnementDetailsView.as_view(),name='detail_registrations') ,
]