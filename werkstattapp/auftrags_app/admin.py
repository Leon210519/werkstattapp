from django.contrib import admin
from .models import Fahrzeug, Auftrag

@admin.register(Fahrzeug)
class FahrzeugAdmin(admin.ModelAdmin):
    list_display = ['kennzeichen', 'marke', 'modell', 'kunde', 'erstellt_am']
    search_fields = ['kennzeichen', 'marke', 'modell']
    list_filter = ['marke', 'erstellt_am']

@admin.register(Auftrag)
class AuftragAdmin(admin.ModelAdmin):
    list_display = ['auftragsnummer', 'fahrzeug', 'status', 'kosten', 'erstellt_am']
    search_fields = ['auftragsnummer', 'beschreibung']
    list_filter = ['status', 'erstellt_am']
