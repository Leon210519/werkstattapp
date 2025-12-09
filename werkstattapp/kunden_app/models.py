from django.db import models


class Kunde(models.Model):
    """Model-Klasse für Kundendaten"""
    vorname = models.CharField(max_length=100)
    nachname = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefon = models.CharField(max_length=20, blank=True)
    adresse = models.TextField(blank=True)
    erstellt_am = models.DateTimeField(auto_now_add=True)
    aktualisiert_am = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Kunde"
        verbose_name_plural = "Kunden"
        ordering = ['nachname', 'vorname']

    def __str__(self):
        return f"{self.vorname} {self.nachname}"
