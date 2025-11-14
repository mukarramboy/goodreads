from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models 
class CustomUser(AbstractUser):
    profile_picture = models.ImageField(upload_to='profile_pics/', null=True, blank=True, default='profile_pics/default.jpg')
