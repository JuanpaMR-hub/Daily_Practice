from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    pass



class Registro(models.Model):
    nombre = models.CharField(max_length=100, blank=False, default="John Doe")


    def __str__(self):
        return self.nombre
