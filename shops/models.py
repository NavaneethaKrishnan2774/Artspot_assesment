from django.db import models

class Shop(models.Model):
    name = models.CharField(max_length=255, unique=True)
    email = models.JSONField(default=list)
    phone = models.JSONField(default=list)
    address = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return self.name
