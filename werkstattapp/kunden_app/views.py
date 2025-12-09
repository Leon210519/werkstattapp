from django.shortcuts import render, get_object_or_404
from django.db.models import Q
from .models import Kunde


def kunden_liste(request):
    """Controller-Logik: Zeigt alle Kunden an"""
    kunden = Kunde.objects.all()
    return render(request, 'kunden_app/kunden_liste.html', {'kunden': kunden})


def kunde_detail(request, kunde_id):
    """Controller-Logik: Zeigt Details eines Kunden an"""
    kunde = get_object_or_404(Kunde, pk=kunde_id)
    return render(request, 'kunden_app/kunde_detail.html', {'kunde': kunde})


def kunde_suchen(request):
    """Controller-Logik: Sucht Kunden nach verschiedenen Kriterien"""
    query = request.GET.get('q', '')
    kunden = []
    
    if query:
        kunden = Kunde.objects.filter(
            Q(vorname__icontains=query) |
            Q(nachname__icontains=query) |
            Q(email__icontains=query) |
            Q(telefon__icontains=query)
        )
    
    return render(request, 'kunden_app/kunde_suchen.html', {'kunden': kunden, 'query': query})
