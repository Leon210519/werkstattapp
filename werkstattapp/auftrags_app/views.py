from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Q
from .models import Auftrag, Fahrzeug
from kunden_app.models import Kunde


def auftrags_liste(request):
    """Controller-Logik: Zeigt alle Aufträge an"""
    auftraege = Auftrag.objects.all().select_related('fahrzeug', 'fahrzeug__kunde')
    return render(request, 'auftrags_app/auftrags_liste.html', {'auftraege': auftraege})


def auftrag_neu(request):
    """Controller-Logik: Erstellt einen neuen Auftrag"""
    if request.method == 'POST':
        # Hier würde die Formularverarbeitung stattfinden
        # Vereinfachtes Beispiel ohne Form-Klasse
        pass
    
    fahrzeuge = Fahrzeug.objects.all().select_related('kunde')
    return render(request, 'auftrags_app/auftrag_neu.html', {'fahrzeuge': fahrzeuge})


def auftrag_detail(request, auftrag_id):
    """Controller-Logik: Zeigt Details eines Auftrags an"""
    auftrag = get_object_or_404(Auftrag.objects.select_related('fahrzeug', 'fahrzeug__kunde'), 
                                 pk=auftrag_id)
    return render(request, 'auftrags_app/auftrag_detail.html', {'auftrag': auftrag})


def auftrag_suchen(request):
    """Controller-Logik: Sucht Aufträge nach verschiedenen Kriterien"""
    query = request.GET.get('q', '')
    status = request.GET.get('status', '')
    auftraege = []
    
    if query or status:
        auftraege = Auftrag.objects.all().select_related('fahrzeug', 'fahrzeug__kunde')
        
        if query:
            auftraege = auftraege.filter(
                Q(auftragsnummer__icontains=query) |
                Q(beschreibung__icontains=query) |
                Q(fahrzeug__kennzeichen__icontains=query) |
                Q(fahrzeug__kunde__nachname__icontains=query)
            )
        
        if status:
            auftraege = auftraege.filter(status=status)
    
    return render(request, 'auftrags_app/auftrag_suchen.html', {
        'auftraege': auftraege, 
        'query': query, 
        'status': status,
        'status_choices': Auftrag.STATUS_CHOICES
    })
