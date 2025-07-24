from django.contrib import admin
from django.urls import path
from .views import *


urlpatterns = [
    path('dashboard',dashboard,name='dashboard'),
    path('dashboard_client',dashboard_client,name='dashboard_client'),
    path('formulaire',formulaire,name='formulaire'),
    path('repassage',repassage,name='repassage'),
    path('blanchissage',blanchissage,name='blanchissage'),
    path('suivie',suivie,name='suivie'),
    path('historique',historique,name='historique'),
    path('messagerie',messagerie,name='messagerie'),
    path('paiement',paiement,name='paiement'),
    path('lessivage',lessivage,name='lessivage'),
    path('repass',repass,name='repass'),
    path('blanchis',blanchir,name='blanchir'),
    path('client',client,name='client'),
    path('stock',stock,name='stock'),
    path('total_prix',total_prix,name='total_prix'),
    path('imprime/<str:type>/<int:pk>/',imprime,name='imprime'),
    path('commande_json/<str:type>/<int:pk>/', detail_json, name='detail_json'),
    path('imprime_client/<str:type>/<int:pk>/',imprime_client,name='imprime_client'),
]
