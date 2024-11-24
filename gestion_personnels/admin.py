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

>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
admin.site.register(Personnel, PersonnelAdmin)