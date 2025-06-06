from django.db import models
from django.contrib.auth.models import User

class Donation(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    pickup_preference = models.CharField(max_length=10, choices=[
        ('dropoff', 'Je déposerai les articles'),
        ('pickup', 'Je souhaite une collecte à domicile'),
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
        ('premium', 'Express'),
        ('express', 'Normal'),
    ])
    consent = models.BooleanField()
    date = models.DateTimeField(auto_now_add=True)
    prix_total = models.CharField(default=0)
    statut = models.CharField(default="en attente")
    code_unique = models.CharField(max_length=5, default="default=generate_code_unique")

    def __str__(self):
        return f"Donation de {self.name} du {self.date.strftime('%d/%m/%Y')}"




class Repassage(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    # email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    pickup_preference = models.CharField(max_length=10, choices=[
        ('dropoff', 'Je déposerai les articles'),
        ('pickup', 'Je souhaite une collecte à domicile'),
    ])
    type_Vetement = models.CharField(max_length=100)
    quantity = models.IntegerField()
    description = models.TextField(blank=True, null=True)
    service = models.CharField(max_length=10, choices=[
        ('express', 'Express'),
        ('normal', 'Normal'),
    ])
    # consent = models.BooleanField()
    date = models.DateTimeField(auto_now_add=True)
    prix_total = models.CharField(default=0)
    statut = models.CharField(default="en attente")
    code_unique = models.CharField(max_length=5,default="default=generate_code_unique")

    def __str__(self):
        return f"Repassage de {self.name} du {self.date.strftime('%d/%m/%Y')}"
    


class Blanchissage(models.Model):
    utilisateur = models.ForeignKey(User, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    # email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.TextField()
    pickup_preference = models.CharField(max_length=10, choices=[
        ('dropoff', 'Je déposerai les articles'),
        ('pickup', 'Je souhaite une collecte à domicile'),
    ])
    type_Vetement = models.CharField(max_length=100)
    quantity = models.IntegerField()
    description = models.TextField(blank=True, null=True)
    service = models.CharField(max_length=10, choices=[
        ('premium', 'Express'),
        ('express', 'Normal'),
    ], null=False)
    # consent = models.BooleanField()
    date = models.DateTimeField(auto_now_add=True)
    prix_total = models.CharField(default=0)
    statut = models.CharField(default="en attente")
    code_unique = models.CharField(max_length=5, default="default=generate_code_unique")

    def __str__(self):
        return f"Repassage de {self.name} du {self.date.strftime('%d/%m/%Y')}"
    






class Message(models.Model):
    sender = models.ForeignKey(User, on_delete = models.CASCADE, related_name = 'sent_messages')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_messages')
    texte = models.TextField()
    fichier = models.FileField(upload_to='messages/', null=True, blank=True)
    date_envoye = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"De {self.sender} à {self.receiver}"