from django.db import models
from phonenumber_field.modelfields import PhoneNumberField

class Category(models.Model):
    category_name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.category_name

class Reclama(models.Model):
    product_name = models.CharField(max_length=100, unique=True)
    price = models.PositiveIntegerField()
    phone_num = PhoneNumberField()
    description = models.TextField()
    product_type = models.BooleanField()
    created_date = models.DateField(auto_now_add=True)
    image = models.ImageField(null=True, blank=True)

    def __str__(self):
        return self.product_name