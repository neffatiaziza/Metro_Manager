<<<<<<< HEAD
from django.contrib import admin
from .models import Personnel

# Register your models here.
class PersonnelAdmin(admin.ModelAdmin):
    list_display=('last_name', 'first_name', 'poste')
    pass

=======
from django.contrib import admin
from .models import Personnel

# Register your models here.
class PersonnelAdmin(admin.ModelAdmin):
    list_display=('last_name', 'first_name', 'poste')
    pass

>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
admin.site.register(Personnel, PersonnelAdmin)