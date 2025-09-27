from django.shortcuts import render,redirect
from checkout.models import CheckoutOrder
from .models import Expense
from django.db.models import Sum
from django.contrib import messages
from django.shortcuts import get_object_or_404, render

def financial_dashboard(request):
    income = CheckoutOrder.objects.filter(is_paid=True).aggregate(total=Sum('total_price'))['total'] or 0
    expenses = Expense.objects.aggregate(total=Sum('amount'))['total'] or 0
    profit = income - expenses
    orders = CheckoutOrder.objects.filter(is_paid=True)

    return render(request, 'financial_dashboard.html', {
        'income': income,
        'expenses': expenses,
        'profit': profit,
        'orders': orders
    })

def add_expense(request):
    if request.method == 'POST':
        description = request.POST.get('description')
        amount = request.POST.get('amount')
        category = request.POST.get('category')

        if not all([description, amount, category]):
            messages.error(request, "All fields are required.")
        else:
            Expense.objects.create(description=description, amount=amount, category=category)
            messages.success(request, "Expense added successfully.")
            return redirect('financial_dashboard')

    return render(request, 'add_expense.html')


def invoice_view(request, order_id):
    order = get_object_or_404(CheckoutOrder, id=order_id)
    return render(request, 'invoice.html', {'order': order})