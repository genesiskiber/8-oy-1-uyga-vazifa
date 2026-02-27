from django.db import models

from django.db import models


class Car(models.Model):
    name = models.CharField(max_length=100,verbose_name="Car name")
    brand = models.CharField(max_length=100,verbose_name="Car brand")
    year = models.IntegerField(verbose_name="Car year")
    color = models.CharField(max_length=50,verbose_name="Car color")
    price = models.IntegerField(verbose_name="Car price")
    mileage = models.IntegerField(default=0,verbose_name="Car mileage")

    def __str__(self):
        return self.name


class Owner(models.Model):
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name="owners",verbose_name="Car")
    full_name = models.CharField(max_length=120,verbose_name="Full name")
    phone = models.CharField(max_length=20,verbose_name="Phone")
    address = models.CharField(max_length=200,verbose_name="Address")
    passport = models.CharField(max_length=20,verbose_name="Passport")
    created_at = models.DateTimeField(auto_now_add=True,verbose_name="Created at")

    def __str__(self):
        return self.full_name