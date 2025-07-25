from django.db import models
from django.contrib.auth.models import User
from AUTH.models import Client




class Vetement(models.Model):
    type_vetement = models.CharField(max_length=100)
    libelle = models.CharField(max_length=255, blank=True, null=True)

    def __str__(self):
        return f"{self.type_vetement} ({self.libelle if self.libelle else 'N/A'})"
    


class Service(models.Model):
    
    utilisateur = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='services')
    TYPE_SERVICE_CHOICES = [
        ('lavage', 'Lavage Simple'),
        ('nettoyage_sec', 'Nettoyage à Sec'),
        ('repassage', 'Repassage Uniquement'),
        ('blanchissage', 'Blanchissage'),
    ]
    type_service = models.CharField(max_length=50, choices=TYPE_SERVICE_CHOICES)
    date_creation = models.DateField(auto_now_add=True)
    statut = models.CharField(max_length=50, default='En File d Attente')
    genre = models.CharField(max_length=50, blank=True, null=True)
    prix = models.DecimalField(max_digits=10, decimal_places=2)
    quantite = models.IntegerField(default=1) # Quantité minimum pour ce service
    code_unique = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True, null=True)
    couleurs = models.CharField(max_length=255, blank=True, null=True, help_text="Ex: 'Toutes', 'Claires', 'Foncées'")

    def __str__(self):
        return f"{self.code_unique} - {self.type_service} ({self.prix} XAF)"
    

class Traitement(models.Model):

    utilisateur = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='traitement')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, related_name='traitements')
    vetement = models.ForeignKey(Vetement, on_delete=models.CASCADE, related_name='traitements')
    quantite = models.IntegerField(default=1)
    couleur = models.CharField(max_length=50, blank=True, null=True)
    prix_estimatif = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(blank=True, null=True)
    image = models.ImageField(upload_to='traitement_images/', blank=True, null=True)
    date_enregistrement_traitement = models.DateTimeField(auto_now_add=True)
    statut_traitement = models.CharField(max_length=50, default='En File d Attente')
    notes_internes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Traitement pour {self.vetement.type_vetement} ({self.service.code_unique}) - {self.prix_estimatif} XAF"