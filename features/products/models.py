from django.db import models
from django.urls import reverse

# Create your models here.


class Product(models.Model):
    name  = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=10,decimal_places=2)
    stock = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
         ordering = ['-created_at']

    def __str__(self): # for showing object name
         return self.name

   # ১. Details পেজের জন্য (Django-র স্ট্যান্ডার্ড নাম)
    def get_absolute_url(self):
        return reverse('products:details', args=[self.pk])

    # ২. Delete করার জন্য (তোমার নিজের বানানো মেথড)
    def get_delete_url(self):
        return reverse('products:delete', args=[self.pk])

    # ৩. Edit করার জন্য (চাইলে এটাও বানাতে পারো)
    def get_update_url(self):
        return reverse('products:update', args=[self.pk])