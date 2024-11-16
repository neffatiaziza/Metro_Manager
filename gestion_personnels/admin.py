from django.contrib import admin
from .models import Personnel


# Register your models here.
class PersonnelAdmin(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "poste")
    pass


admin.site.register(Personnel, PersonnelAdmin)
