from django.db import models
from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Client(models.Model):
    
    user = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)
    fullname = models.CharField(max_length=50)
    email = models.EmailField(max_length=30,unique=True)
    phone = models.IntegerField(blank=True)
    ville = models.CharField(max_length=50)
    quartier = models.CharField(max_length=50)
    rue = models.CharField(max_length=50)
    password = models.CharField(max_length=10)

    def __str__(self):
        return self.fullname
