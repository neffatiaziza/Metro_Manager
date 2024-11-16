from django.urls import path
from . import views
from .views import *

urlpatterns = [
    # path('', views.index_metro, name='index'),
    path("list/", metroListView.as_view(), name="metro_list"),
]
