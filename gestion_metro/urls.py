from django.urls import path
from . import views
from .views import  *
<<<<<<< HEAD


=======
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
urlpatterns = [

    #path('', views.index_metro, name='index'),
    path('list/', metroListView.as_view(), name='metro_list'),
<<<<<<< HEAD
    path('rate_metro/<int:metro_id>/', views.rate_metro, name='rate_metro'),
    path('metro/<int:metro_id>/', views.metro_detail, name='metro_detail'),
    path('jeuserpent/', views.jeuserpent_view, name='jeuserpent'),
    path('cerclegame/', views.serpentgame_view, name='cerclegame'),
    path('adventuregame/', views.adventure_game_view, name='adventuregame'),
    path('games/', views.games_view, name='games'),
    path('jeuxcartes/', views.cartes_view, name='jeuxcartes'),
    path('statistics/', views.metro_statistics, name='metro_statistics'),
   

]
    
=======
]
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
