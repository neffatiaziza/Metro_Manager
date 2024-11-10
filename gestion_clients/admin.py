<<<<<<< HEAD
from django.contrib import admin
from .models import AppClient
from .models import Ticket

# Register your models here.
class AppClientAdmin(admin.ModelAdmin):
    list_display = ( 'username','first_name', 'last_name', 'email', 'phone', 'password','adress','date_created')

admin.site.register(AppClient, AppClientAdmin)

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
=======
from django.contrib import admin
from .models import AppClient
from .models import Ticket

# Register your models here.
class AppClientAdmin(admin.ModelAdmin):
    list_display = ( 'username','first_name', 'last_name', 'email', 'phone', 'password','adress','date_created')

admin.site.register(AppClient, AppClientAdmin)

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
    list_display = ('depart', 'destination', 'prix')