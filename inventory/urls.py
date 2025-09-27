from django.urls import path
from . import views

urlpatterns = [
    path('inventory', views.inventory_list, name='inventory_list'),
    path('add/', views.add_inventory_item, name='add_inventory_item'),
    path('edit/<int:item_id>/', views.edit_inventory_item, name='edit_inventory_item'),
    
]


