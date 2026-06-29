from django.contrib.auth.models import AbstractUser
from django.db import models

from rest_framework.authtoken.models import Token
#

# class User(AbstractUser):
#     email = models.EmailField(unique=True)
#     password = models.CharField(max_length=20, blank=True, null=True)


class User(AbstractUser):
    def token(self):
        try:
            token = Token.objects.get(user=self)
        except Token.DoesNotExist:
            token = Token.objects.create(user=self)
        return token.key