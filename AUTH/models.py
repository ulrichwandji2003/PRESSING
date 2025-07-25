from django.db import models
from django.contrib.auth.models import User
from django.contrib.auth.models import AbstractUser

# Create your models here.


class Client(AbstractUser):
    
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    email = models.EmailField(unique=True, max_length=191)
    phone = models.CharField(max_length=10, blank=True, null=True)
    ville = models.CharField(max_length=10, blank=True, null=True)
    quartier = models.CharField(max_length=10, blank=True, null=True)
    rue = models.CharField(max_length=15, blank=True, null=True)

    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name=('groups'),
        blank=True,
        help_text=(
            'The groups this user belongs to. A user will get all permissions '
            'granted to each of their groups.'
        ),
        related_name="client_set_groups",
        related_query_name="client_group",
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name=('user permissions'),
        blank=True,
        help_text=('Specific permissions for this user.'),
        related_name="client_user_permissions",
        related_query_name="client_permission",
    )

    EMAIL_FIELD = 'email'
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = [] # IMPORTANT: Si vous voulez le conserver et le remplir à la création.

    def __str__(self):
        return self.username
