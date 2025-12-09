from django.urls import path
from . import views

app_name = 'kunden_app'

urlpatterns = [
    path('', views.kunden_liste, name='kunden_liste'),
    path('<int:kunde_id>/', views.kunde_detail, name='kunde_detail'),
    path('suchen/', views.kunde_suchen, name='kunde_suchen'),
]
