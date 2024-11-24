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
    list_display = ('depart', 'destination', 'prix')
=======
from django.contrib import admin
from .models import AppClient

# Register your models here.
class AppClientAdmin(admin.ModelAdmin):
    pass

admin.site.register(AppClient, AppClientAdmin)
>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
