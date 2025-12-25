from django.db import models
from django.contrib.auth.models import User

description = models.TextField(default="")


class Product(models.Model):
    name = models.CharField(max_length=150)
    price = models.IntegerField()
    image = models.URLField()
    description = models.TextField()

    def __str__(self):
        return self.name


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)
    created_at = models.DateTimeField(auto_now_add=True)
