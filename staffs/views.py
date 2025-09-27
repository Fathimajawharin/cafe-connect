from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from accounts.models import StaffModel, CustomUser
from checkout.models import CheckoutOrder
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.views.decorators.http import require_POST
from django.views.decorators.cache import never_cache



def staff_login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        
        if not email or not password:
            messages.error(request, "⚠️ Both email and password are required.")

        user = authenticate(request, username=email, password=password)
        if user is not None:
            try:
                staff = StaffModel.objects.get(user=user)
                login(request, user)
                return redirect('staff_login_redirect_view')
            except StaffModel.DoesNotExist:
                messages.error(request, '❌ You are not registered as staff.')
        else:
            messages.error(request, '❌ Invalid credentials.')

    return render(request, 'staff_login.html')

@never_cache
def staff_login_redirect_view(request):
    try:
        staff = StaffModel.objects.get(user=request.user)
        if staff.role == 'manager':    
            return redirect('manager_dashboard')
        elif staff.role == 'delivery':
            return redirect('delivery_dashboard')
    except StaffModel.DoesNotExist:
        return render(request, 'not_authorized.html')
    return render(request, 'not_authorized.html')

@never_cache
@login_required(login_url='staff_login')
def manager_dashboard(request):
    staff = StaffModel.objects.get(user=request.user)
    if staff.role != 'manager':
        return redirect('staff_login_redirect_view')

    orders = CheckoutOrder.objects.all()
    staffs = StaffModel.objects.all()
    return render(request, 'manager_dashboard.html', {
        'orders': orders,
        'staffs': staffs
    })

@never_cache
@login_required(login_url='staff_login')
def delivery_dashboard(request):
    staff = StaffModel.objects.get(user=request.user)
    if staff.role != 'delivery':
        return redirect('staff_login_redirect_view')

    orders = CheckoutOrder.objects.filter(assigned_staff=request.user)
    return render(request, 'delivery_dashboard.html', {
        'orders': orders
    })


@login_required(login_url='staff_login')
def update_order_status(request, order_id):
    order = get_object_or_404(CheckoutOrder, id=order_id)

    if order.assigned_staff != request.user:
        return HttpResponseForbidden("Not allowed!")

    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in ['pending', 'preparing', 'delivered']:
            order.status = new_status
            order.save()
            return redirect('delivery_dashboard')

    return render(request, 'update_status.html', {
        'order': order
    })


@require_POST
@login_required(login_url='staff_login')
def assign_staff_to_order(request, order_id):
    staff = StaffModel.objects.get(user=request.user)
    if staff.role != 'manager':
        return HttpResponseForbidden("Only managers can assign staff.")

    order = get_object_or_404(CheckoutOrder, id=order_id)
    staff_id = request.POST.get('staff_id')

    if staff_id:
        assigned_user = get_object_or_404(CustomUser, id=staff_id)
        order.assigned_staff = assigned_user
    else:
        order.assigned_staff = None

    order.save()
    return redirect('manager_dashboard')


def staff_logout_view(request):
    logout(request)
    return redirect('staff_login')
