from .views import *
from django.urls import path

urlpatterns = [
    # ... autres URLs ...
    path('inscription', inscription, name='inscription'),
    path('connexion', connexion, name='connexion'),
]