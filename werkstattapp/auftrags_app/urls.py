from django.urls import path
from . import views

app_name = 'auftrags_app'

urlpatterns = [
    path('', views.auftrags_liste, name='auftrags_liste'),
    path('neu/', views.auftrag_neu, name='auftrag_neu'),
    path('<int:auftrag_id>/', views.auftrag_detail, name='auftrag_detail'),
    path('suchen/', views.auftrag_suchen, name='auftrag_suchen'),
]
