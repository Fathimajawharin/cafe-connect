from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Supplier

@login_required
def supplier_list(request):
    suppliers = Supplier.objects.all()
    return render(request, 'supplier_list.html', {'suppliers': suppliers})

@login_required
def add_supplier(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        contact = request.POST.get('contact', '').strip()
        items_supplied = request.POST.get('items_supplied', '').strip()

        if not all([name, contact, items_supplied]):
            messages.error(request, "⚠️ All fields are required.")
            return render(request, 'add_supplier.html')

        Supplier.objects.create(
            name=name,
            contact=contact,
            items_supplied=items_supplied
        )
        messages.success(request, "✅ Supplier added successfully.")
        return redirect('supplier_list')

    return render(request, 'add_supplier.html')

@login_required
def edit_supplier(request, supplier_id):
    supplier = get_object_or_404(Supplier, id=supplier_id)
    
    if request.method == 'POST':
        supplier.name = request.POST.get('name', '').strip()
        supplier.contact = request.POST.get('contact', '').strip()
        supplier.items_supplied = request.POST.get('items_supplied', '').strip()
        supplier.save()

        messages.success(request, "✅ Supplier updated successfully.")
        return redirect('supplier_list')

    return render(request, 'edit_supplier.html', {'supplier': supplier})
