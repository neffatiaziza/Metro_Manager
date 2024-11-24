<<<<<<< HEAD
from django.urls import path
from .views import *  

urlpatterns = [
    path('list/',AbonnementListView.as_view(),name='list_registrations') ,
    path('details/<int:pk>',AbonnementDetailsView.as_view(),name='detail_registrations') ,
    path('<int:regis_id>/acheter/', AchatProcess, name='acheter_registrations'),
    path('purchases/',PurchaseListView.as_view(),name='purchases') ,
    path('delete/<int:pk>',PurchaseDeleteView.as_view(),name='delete_purchases') ,
    path('<int:achat_id>/update',UpdatePurchase,name='update_purchases') ,
=======
from django.urls import path
from . import views

urlpatterns = [
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
]