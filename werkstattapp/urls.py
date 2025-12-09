"""
URL Configuration for werkstatt-app-projekt.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('kunden/', include('kunden_app.urls')),
    path('auftraege/', include('auftrags_app.urls')),
]
