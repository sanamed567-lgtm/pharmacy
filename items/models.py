from django.db import models

# Create your models here.
class Item(models.Model):
    name = models.CharField(max_length=100)
    quantity = models.PositiveIntegerField(null=True, blank=True)
    expiry_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.name
    
    class Meta:
        ordering = ['name']
