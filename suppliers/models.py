
from django.db import models
from inventory.models import InventoryItem  # Optional link to inventory

class Supplier(models.Model):
    name = models.CharField(max_length=100)
    contact = models.CharField(max_length=100)
    items_supplied = models.TextField(help_text="List the items supplied by this supplier")
    last_delivery_date = models.DateField(null=True, blank=True)
    inventory_items = models.ManyToManyField(InventoryItem, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
