from django.contrib import admin
from .models import AppClient

# Register your models here.
class AppClientAdmin(admin.ModelAdmin):
    pass

admin.site.register(AppClient, AppClientAdmin)