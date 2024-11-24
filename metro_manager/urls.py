<<<<<<< HEAD
"""
URL configuration for metro_manager project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', include('gestion_clients.urls')),
    path('admin/', admin.site.urls),
    path('abonnements/', include('gestion_abonnements.urls')),
    path('metro/', include('gestion_metro.urls')),
    path('trajets/', include('gestion_trajets.urls')),
    path('personnels/', include('gestion_personnels.urls')),
    path('stations/', include('gestion_des_stations.urls')),
    path('conge/', include('gestion_conge.urls')),
    path('reclamations/', include('gestion_reclamations.urls')),
    
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT) 
=======
"""
URL configuration for metro_manager project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include


urlpatterns = [
    path('', include('shared.urls')),
    path('admin/', admin.site.urls),
    path('abonnements/', include('gestion_abonnements.urls')),
    path('metro/', include('gestion_metro.urls')),
    path('clients/', include('gestion_clients.urls')),
    path('trajets/', include('gestion_trajets.urls')),
    path('personnels/', include('gestion_personnels.urls')),
    path('stations/', include('gestion_des_stations.urls')),
    path('reclamations/', include('gestion_reclamations.urls')),
]
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
