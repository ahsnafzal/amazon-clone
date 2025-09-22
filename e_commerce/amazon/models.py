from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse

class Product(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField(default='No Description available')
    price=models.DecimalField(max_digits=10, decimal_places=2)
    origin=models.CharField(max_length=100)
    owner=models.ForeignKey(User, on_delete=models.CASCADE)
    image=models.ImageField(default='default.jpg', upload_to='product_images')

#creating this function so after saving these details of product by a user redirect to home page
    def get_absolute_url(self):
        return reverse('amazon_product')
    
    def __str__(self):
        return self.title

class Cart(models.Model):
    item=models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity=models.PositiveIntegerField(default=1)
    def __str__(self):
        return f"{self.item}, {self.quantity}"

# Create your models here.
