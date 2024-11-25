from django.contrib import admin
from .models import *
from django.utils.html import format_html
from django.utils import timezone
from django.urls import path
from django.shortcuts import render


# Register your models here.


class AbonnementDateFilter(admin.SimpleListFilter):
    title = "Abonnement date d'expiration"
    parameter_name = 'abonnement_date' 

    def lookups(self, request, queryset):
        return (
            ('past', 'Past Abonnements'),
            ('upcoming', 'Upcoming Abonnements'),
            ('today', 'Today Abonnements'),
        )
    
    def queryset(self, request, queryset):
        today = timezone.now()
        if self.value() == 'past':
            return queryset.filter(ends_at__lt = today)
        if self.value() == 'upcoming':
            return queryset.filter(created_at__gt = today)
        if self.value() == 'today':
            return queryset.filter(ends_at__gt = today ,created_at__lt = today)
        return queryset

class AbonnementAdminView(admin.ModelAdmin) :
    
    list_display = ('title', 'type_abonnement', 'duree_abonnement', 'prix_abonnement', 'statut_abonnement' ,'created_at' ,'updated_at' ,'ends_at', 'Confirmed' ,'Image')

    def Image(self, obj):
        if obj.program:
            return format_html('<img src="{}" style="width: 100px; height: auto;" />', obj.program.url)
        return "No image"

    ordering = ('type_abonnement', 'prix_abonnement')
    list_per_page = 5
    readonly_fields = ('created_at' ,'updated_at')

    actions = ['Delete_past_abonnements', 'Confirm_abonnements',]

    def Delete_past_abonnements(self, request, queryset):
        today = timezone.now()
        queryset.filter(ends_at__lt = today).delete()

        self.message_user(request, "Selected abonnements have been deleted")
    
    def Confirm_abonnements(self, request, queryset):
        today = timezone.now()
        queryset.filter(ends_at__gt = today).update(Confirmed=True)
        queryset.filter(ends_at__lt = today).update(Confirmed=False)

        self.message_user(request, "Selected abonnements have been Confirmed(Past abonnements Have been Unconfirmed)")

    Delete_past_abonnements.short_description = "Delete past abonnements"

    Confirm_abonnements.short_description = "Confirm abonnements"

    fieldsets = (
        ('Description',
        {
            'fields': ('title' ,'type_abonnement',),
        }
        ),
        ('Horaires',
        {
            'fields': ('ends_at' ,'duree_abonnement',),
        }
        ),
        ('Informations de l abonnement', {
            'fields': ('prix_abonnement' ,'statut_abonnement'),
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            
        }),
        ('program', {
            'fields': ('program',),
            
        }),
        ('More', {
            'fields': ('Confirmed',),
            
        }),
    )

    list_filter = ('type_abonnement' ,'Confirmed' ,AbonnementDateFilter)

    search_fields = ('type_abonnement' ,'title')

admin.site.register(Abonnement ,AbonnementAdminView)



class AchatAdminView(admin.ModelAdmin) :

    list_display = ('client' ,'abonnement' ,'date_achat' ,'renouvellement_auto' ,'Image')  
    
    list_per_page = 5


    def Image(self, obj):
        if obj.Qr_achat:
            return format_html('<img src="{}" style="width: 100px; height: auto;" />', obj.Qr_achat.url)
        return "No image"

    readonly_fields = ('date_achat' ,)   


admin.site.register(Achat ,AchatAdminView)

class RatingAdminView(admin.ModelAdmin) :

    list_display = ('client' ,'abonnement' ,'description' ,'date_rating' ,'rate')  

    readonly_fields = ('date_rating' ,)   


admin.site.register(Rating ,RatingAdminView)