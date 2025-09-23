from django.db import models

# Create your models here.
class Store(models.Model):
    name = models.CharField(max_length=100)
    zip = models.IntegerField()
    address = models.CharField(max_length=50)
    hour_open = models.TimeField()
    hour_close = models.TimeField()

    def __str__(self):
        return self.name


class GroceryItem(models.Model):
    store_id = models.ForeignKey(Store, on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    brand = models.CharField(max_length=50)
    price = models.DecimalField(decimal_places=2, max_digits=2)
    availability = models.PositiveIntegerField()

    def __str__(self):
        return self.name

