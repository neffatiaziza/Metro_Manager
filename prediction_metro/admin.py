from django.contrib import admin
from .models import predicting
# Register your models here.
class predictAdmin(admin.ModelAdmin):

    change_list_template = "admin/prediction.html"


admin.site.register(predicting, predictAdmin)