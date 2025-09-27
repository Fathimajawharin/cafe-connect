from django.db import models

class Menu(models.Model):
    CATEGORY_CHOICES = [
        ('BEVERAGES', 'Beverages'),
        ('FRIES', 'Fries'),
        ('DESSERT', 'Dessert'),
        ('SEAFOODS', 'Seafoods'),
    ]
    name=models.CharField(max_length=100)
    description=models.TextField()
    price=models.DecimalField(max_digits=6, decimal_places=2)
    image=models.ImageField(upload_to='menu_images/',null=True,blank=True)
    category=models.CharField(max_length=50,choices=CATEGORY_CHOICES)
    is_available=models.BooleanField(default=True)

    def __str__(self):
        return self.name