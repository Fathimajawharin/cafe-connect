from django.shortcuts import render
from checkout.models import CheckoutOrder

def order_list(request):
    orders = CheckoutOrder.objects.all()
    return render(request, 'order_management.html',{'orders':orders})
