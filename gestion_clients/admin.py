from django.contrib import admin
from .models import AppClient
from .models import Ticket


# Register your models here.
class AppClientAdmin(admin.ModelAdmin):
    list_display = (
        "username",
        "first_name",
        "last_name",
        "email",
        "phone",
        "password",
        "adress",
        "date_created",
    )


admin.site.register(AppClient, AppClientAdmin)


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("depart", "destination", "prix")
