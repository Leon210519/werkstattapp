from django.contrib import admin
from .models import Kunde

@admin.register(Kunde)
class KundeAdmin(admin.ModelAdmin):
    list_display = ['vorname', 'nachname', 'email', 'telefon', 'erstellt_am']
    search_fields = ['vorname', 'nachname', 'email', 'telefon']
    list_filter = ['erstellt_am']
