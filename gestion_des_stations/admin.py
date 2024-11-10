<<<<<<< HEAD
from django.contrib import admin
from .models import Station

# Register your models here.
class StationAdmin(admin.ModelAdmin):
    pass

=======
from django.contrib import admin
from .models import Station

# Register your models here.
class StationAdmin(admin.ModelAdmin):
    pass

>>>>>>> aa1e06e806bf82568ff0cdca37af21690ba9919e
admin.site.register(Station, StationAdmin)