from django.contrib import admin
from .models import Station

# Register your models here.
class StationAdmin(admin.ModelAdmin):
    pass

admin.site.register(Station, StationAdmin)