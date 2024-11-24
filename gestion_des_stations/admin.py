<<<<<<< HEAD
from django.contrib import admin
from .models import Station

# Register your models here.
class StationAdmin(admin.ModelAdmin):
    list_display = ('nom_station', 'emplacement', 'status', 'type')
    search_fields = ['nom_station', 'emplacement', 'status', 'type']
    list_filter = ['status', 'type']
    ordering = ['nom_station']
    
    # Disposition des champs dans l'interface admin
    fieldsets = (
        (None, {
            'fields': ('nom_station', 'emplacement')
        }),
        ('Détails de station', {
            'fields': ('status', 'type'),
            
        }),
    )

=======
from django.contrib import admin
from .models import Station

# Register your models here.
class StationAdmin(admin.ModelAdmin):
    pass

>>>>>>> 53e2718ec56860aafc8d8c8fc22dc12b160651a3
admin.site.register(Station, StationAdmin)