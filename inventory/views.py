from django.shortcuts import render, redirect, get_object_or_404
from .models import InventoryItem
from django.contrib.auth.decorators import login_required
from django.views.decorators.cache import never_cache

@never_cache
@login_required(login_url='staff_login')
def inventory_list(request):
    items = InventoryItem.objects.all()
    return render(request, 'inventory_list.html', {'items': items})

@never_cache
@login_required(login_url='staff_login')
def add_inventory_item(request):
    if request.method == 'POST':
        InventoryItem.objects.create(
            name=request.POST.get('name'),
            quantity=request.POST.get('quantity'),
            unit=request.POST.get('unit'),
            low_stock_threshold=request.POST.get('low_stock_threshold'),
        )
        
        
        return redirect('inventory_list')
    return render(request, 'add_inventory_item.html')

@never_cache
@login_required(login_url='staff_login')
def edit_inventory_item(request, item_id):
    item = get_object_or_404(InventoryItem, id=item_id)
    if request.method == 'POST':
        item.name = request.POST.get('name')
        item.quantity = request.POST.get('quantity')
        item.unit = request.POST.get('unit')
        item.low_stock_threshold = request.POST.get('low_stock_threshold')
        item.save()
        return redirect('inventory_list')
    return render(request, 'edit_inventory_item.html', {'item': item})
