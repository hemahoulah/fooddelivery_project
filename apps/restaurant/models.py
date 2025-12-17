from django.db import models
from django.contrib.auth.models import User
from apps.customer.models import Dish, Restaurant

class RestaurantProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    restaurant = models.OneToOneField(Restaurant, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username
