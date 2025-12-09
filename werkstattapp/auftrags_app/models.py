from django.db import models
from kunden_app.models import Kunde


class Fahrzeug(models.Model):
    """Model-Klasse für Fahrzeugdaten"""
    kunde = models.ForeignKey(Kunde, on_delete=models.CASCADE, related_name='fahrzeuge')
    marke = models.CharField(max_length=100)
    modell = models.CharField(max_length=100)
    kennzeichen = models.CharField(max_length=20, unique=True)
    fahrgestellnummer = models.CharField(max_length=50, blank=True)
    erstzulassung = models.DateField(null=True, blank=True)
    erstellt_am = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Fahrzeug"
        verbose_name_plural = "Fahrzeuge"
        ordering = ['kennzeichen']

    def __str__(self):
        return f"{self.marke} {self.modell} ({self.kennzeichen})"


class Auftrag(models.Model):
    """Model-Klasse für Aufträge"""
    STATUS_CHOICES = [
        ('NEU', 'Neu'),
        ('IN_BEARBEITUNG', 'In Bearbeitung'),
        ('ERLEDIGT', 'Erledigt'),
        ('ABGERECHNET', 'Abgerechnet'),
    ]

    fahrzeug = models.ForeignKey(Fahrzeug, on_delete=models.CASCADE, related_name='auftraege')
    auftragsnummer = models.CharField(max_length=50, unique=True)
    beschreibung = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='NEU')
    kilometerstand = models.IntegerField(null=True, blank=True)
    kosten = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    erstellt_am = models.DateTimeField(auto_now_add=True)
    aktualisiert_am = models.DateTimeField(auto_now=True)
    abgeschlossen_am = models.DateTimeField(null=True, blank=True)

    class Meta:
        verbose_name = "Auftrag"
        verbose_name_plural = "Aufträge"
        ordering = ['-erstellt_am']

    def __str__(self):
        return f"Auftrag {self.auftragsnummer} - {self.fahrzeug}"
