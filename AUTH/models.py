from django.db import models
from django.db import models
from PRESSING.models import Donation, Repassage, Blanchissage
from django.contrib.auth.models import User

# Create your models here.


class UserProfile(models.Model):
    donation = models.ForeignKey(Donation, on_delete=models.CASCADE, null=True, blank=True)
    repassage = models.ForeignKey(Repassage, on_delete=models.CASCADE, null=True, blank=True)
    blanchissage = models.ForeignKey(Blanchissage, on_delete=models.CASCADE, null=True, blank=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    fullname = models.CharField(max_length=50)
    email = models.EmailField(max_length=30,unique=True)
    photo = models.ImageField(upload_to='profil/', blank=True, null=True,default="profil/photo.jpg")
    password = models.CharField(max_length=10)

    def __str__(self):
        return self.fullname
