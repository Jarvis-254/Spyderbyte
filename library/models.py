from django.db import models

# Create your models here.

class Book(models.Model):
    title    = models.CharField(max_length=50)
    author   = models.CharField(max_length=50)
    category = models.CharField(max_length=100)
    download_link = models.URLField()
    
    def __str__(self):
        return self.title
