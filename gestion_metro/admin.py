from django.contrib import admin
from .models import Metro

# Register your models here.
class MetroAdmin(admin.ModelAdmin):
    pass

admin.site.register(Metro, MetroAdmin)