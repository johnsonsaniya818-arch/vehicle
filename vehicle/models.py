from django.db import models
from django.contrib.auth.models import User



class Vehicle(models.Model):

    name=models.CharField(max_length=200)

    model=models.CharField(max_length=200)

    year=models.CharField(max_length=200)

    user_type=models.CharField(max_length=200)

    price=models.PositiveIntegerField()

    fuel_type=models.CharField(max_length=200)

    running_km=models.PositiveIntegerField()

    owner=models.ForeignKey(User,on_delete=models.CASCADE)

    def __str__(self):
        return self.name


