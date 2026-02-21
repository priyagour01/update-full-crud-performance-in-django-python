from django.db import models

# Create your models here.

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.IntegerField()
    quantity = models.IntegerField()
    description = models.TextField()

    class Meta:
        db_table = "Product"
    def __str__(self):
        return self.name    