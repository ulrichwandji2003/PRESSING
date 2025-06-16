from django.db import models
from django.contrib.auth.models import User

class Donation(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    pickup_preference = models.CharField(max_length=10, choices=[
        ('dépôt', 'Je déposerai les articles'),
        ('collecte', 'Je souhaite une collecte à domicile'),
    ])
    clothing_types = models.CharField(max_length=255)  # Store selected types as comma-separated string
    condition = models.CharField(max_length=10, choices=[
        ('new', 'Neuf (avec étiquettes)'),
        ('likenew', 'Comme neuf (porté une fois ou deux)'),
        ('good', 'Bon état (légères traces d\'usure)'),
        ('fair', 'État correct (usure visible mais portable)'),
    ])
    quantity = models.IntegerField()
    description = models.TextField(blank=True, null=True)
    photos = models.FileField(upload_to='donation_photos/', blank=True, null=True) # Consider using a ManyToMany relation for multiple photos
    service = models.CharField(max_length=10, choices=[
        ('express', 'Express'),
        ('normal', 'Normal'),
    ])
    consent = models.BooleanField()
    date = models.DateField(auto_now_add=True)
    prix_total = models.DecimalField(max_digits=10, decimal_places=2)
    statut = models.CharField(default="En File d'Attente")
    code_unique = models.CharField(max_length=5, default="default=generate_code_unique")

    def __str__(self):
        return f"Donation de {self.name} du {self.date.strftime('%d/%m/%Y') if self.date else ''}"




class Repassage(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    # email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    pickup_preference = models.CharField(max_length=10, choices=[
        ('dépôt', 'Je déposerai les articles'),
        ('collecte', 'Je souhaite une collecte à domicile'),
    ])
    type_Vetement = models.CharField(max_length=100)
    quantity = models.IntegerField()
    description = models.TextField(blank=True, null=True)
    service = models.CharField(max_length=10, choices=[
        ('express', 'Express'),
        ('normal', 'Normal'),
    ])
    # consent = models.BooleanField()
    date = models.DateField(auto_now_add=True)
    prix_total = models.DecimalField(max_digits=10, decimal_places=2)
    statut = models.CharField(default="En File d'Attente")
    code_unique = models.CharField(max_length=5,default="default=generate_code_unique")

    def __str__(self):
        return f"Repassage de {self.name} du {self.date.strftime('%d/%m/%Y') if self.date else ''}"
    


class Blanchissage(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    # email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    pickup_preference = models.CharField(max_length=10, choices=[
        ('dépôt', 'Je déposerai les articles'),
        ('collecte', 'Je souhaite une collecte à domicile'),
    ])
    type_Vetement = models.CharField(max_length=100)
    quantity = models.IntegerField()
    description = models.TextField(blank=True, null=True)
    service = models.CharField(max_length=10, choices=[
        ('express', 'Express'),
        ('normal', 'Normal'),
    ], null=False)
    # consent = models.BooleanField()
    date = models.DateField(auto_now_add=True)
    prix_total = models.DecimalField(max_digits=10, decimal_places=2)
    statut = models.CharField(default="En File d'Attente")
    code_unique = models.CharField(max_length=5, default="default=generate_code_unique")

    def __str__(self):
        return f"Repassage de {self.name} du {self.date.strftime('%d/%m/%Y') if self.date else ''}"
