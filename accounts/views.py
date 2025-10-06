from django.shortcuts import render, redirect
from .models import CustomUser
from menu.models import Menu
from django.contrib import messages
from django.contrib.auth import authenticate, login,logout
from django.views.decorators.cache import never_cache
from django.contrib.auth.decorators import login_required
from .models import StaffModel
from django.shortcuts import get_object_or_404, redirect
from django.utils.timezone import now, timedelta
from django.db.models import Sum
from checkout.models import CheckoutOrder
from django.contrib.auth import get_user_model
from reservations.models import Reservation

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        gender = request.POST['gender']
        phone = request.POST['phone']
        password = request.POST['password']

        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
        elif len(password) < 8 :
            messages.error(request, "Password must be at least 8 characters long.")
        elif not all([username, email, gender, phone, password ]):
            messages.error(request, "⚠️ All fields are required.")
        else:
            user = CustomUser.objects.create_user(username=username, email=email, gender=gender, phone=phone, password=password)
            messages.success(request, "Account created successfully!")
            return redirect('login')  

    return render(request, 'signup.html')

@never_cache
def login_page(request):
    if request.user.is_authenticated:
        return redirect('home')
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']

        if not email or not password:
            messages.error(request, "⚠️ Both email and password are required.")


        user=authenticate(request,email=email,password=password)

        if user:
            if not user.is_active:
                messages.error(request, 'you have been blocked. contact admin')
            else:
                login(request,user)
                return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request,'login.html')

@never_cache
@login_required(login_url='login')
def home(request):
    menus=Menu.objects.filter(is_available=True)
    return render(request,'home.html',{'menus':menus})
    
@never_cache   
def logout_view(request):
    logout(request)
    return redirect('login')

@never_cache
def admin_login(request):
    if request.method == 'POST':
        email = request.POST['email']
        password = request.POST['password']
        if not email or not password:
            messages.error(request, "⚠️ Both email and password are required.")

        user = authenticate(request,email=email,password=password)


        if user is not None and user.is_superuser:
            login(request,user)
            return redirect('admindashboard')
        elif user is not None and not user.is_superuser:
            messages.error(request,'you are not authorized as admin')
        else:
            messages.error(request,'invalid credentials')

    return render(request,'admin_login.html')


@never_cache
@login_required(login_url='adminlogin')
def admin_dashboard(request):
    users=CustomUser.objects.exclude(is_superuser=True)
    return render(request,'admin_dashboard.html',{'users':users})



def block_user(request,id):
    user=CustomUser.objects.get(id=id)
    user.is_active=False
    user.save()
    messages.success(request,"blocked successfully")
    return redirect('admindashboard')

def unblock_user(request,id):
    user=CustomUser.objects.get(id=id)
    user.is_active=True
    user.save()
    messages.success(request,"unblocked successfully")
    return redirect('admindashboard')


@never_cache
def admin_logout(request):
    logout(request)
    return redirect('adminlogin')



@login_required(login_url='login')
def profile_view(request):
    user = request.user
    if request.method == 'POST':
        username = request.POST.get('username')
        phone = request.POST.get('phone')
        profile_photo = request.FILES.get('profile_photo')
        gender = request.POST.get('gender')
        
        
        if not username:
            messages.error(request, 'Username is required!')
            return render(request, 'profile.html', {'user': user})
            
        if not gender:
            messages.error(request, 'Gender is required!')
            return render(request, 'profile.html', {'user': user})
            
        if not phone:
            messages.error(request, 'Phone is required!')
            return render(request, 'profile.html', {'user': user})
        
        try:
            # Update user fields
            user.username = username
            user.phone = phone
            user.gender = gender
            
            # Update profile photo if provided
            if profile_photo:
                user.profile_photo = profile_photo
                
            user.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('profile')
            
        except Exception as e:
            messages.error(request, f'Error updating profile: {str(e)}')
            return render(request, 'profile.html', {'user': user})
    
    return render(request, 'profile.html', {'user': user})



# @login_required
# def add_staff_view(request):

#     if request.method == 'POST':
#         name = request.POST.get('name')
#         role = request.POST.get('role')
#         phone = request.POST.get('phone')

       
    
#         Staff.objects.create(name=name, role=role, phone=phone)

#         messages.success(request, f"{role.title()} '{name}' created successfully.")
#         return redirect('staff_list')  

#     return render(request, 'add_staff.html')


# def staff_list_view(request):
#     staffs=Staff.objects.all()
#     return render(request,'staff_list.html',{'staffs':staffs})



@login_required
def add_staff_view(request):
    if request.method == 'POST':
        # name = request.POST.get('name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        role = request.POST.get('role')
        phone = request.POST.get('phone')
        gender = request.POST.get('gender')

        if not all([username, email, password, role, phone, gender]):
            messages.error(request, "⚠️ All fields are required.")
            return redirect('add_staff')
        if len(password) < 8:
            messages.error(request, "⚠️ Password must be at least 8 characters long.")
            return redirect('add_staff')
        if CustomUser.objects.filter(email=email).exists():
            messages.error(request, "❌ Email already exists.")
            return redirect('add_staff')
        if role not in ['manager', 'delivery']:
            messages.error(request, "⚠️ Invalid role selected.")
            return redirect('add_staff')


        user = CustomUser.objects.create_user(
            username=username,
            email=email,
            password=password,
            phone=phone,
            gender=gender
        )
        user.is_staff = False  # Don't allow admin access
        user.save()

       
        StaffModel.objects.create(user=user, role=role, phone=phone)

        messages.success(request, f"{role.title()} '{username}' added successfully!")
        return redirect('staff_list') 

    return render(request, 'add_staff.html')




@login_required
def staff_list_view(request):
    role_filter = request.GET.get('role')
    if role_filter:
        staff_members = StaffModel.objects.filter(role=role_filter)
    else:
        staff_members = StaffModel.objects.all()
    return render(request, 'staff_list.html', {'staff_members': staff_members})


@login_required
def block_staff_user(request,id):
    staff = get_object_or_404(StaffModel, id=id)
    staff.user.is_active = False  
    staff.user.save()
    messages.success(request, f"{staff.user.username} blocked successfully.")
    return redirect('staff_list')

@login_required
def unblock_staff_user(request,id):
    staff = get_object_or_404(StaffModel, id=id)
    staff.user.is_active = True 
    staff.user.save()
    messages.success(request, f"{staff.user.username} unblocked successfully.")
    return redirect('staff_list')



@login_required
def sales_dashboard(request):
    today = now().date()
    week = today - timedelta(days=7)
    month = today - timedelta(days=30)

    today_total = CheckoutOrder.objects.filter(created_at__date=today, is_paid=True).aggregate(Sum('total_price'))['total_price__sum'] or 0
    week_total = CheckoutOrder.objects.filter(created_at__gte=week, is_paid=True).aggregate(Sum('total_price'))['total_price__sum'] or 0
    month_total = CheckoutOrder.objects.filter(created_at__gte=month, is_paid=True).aggregate(Sum('total_price'))['total_price__sum'] or 0

    return render(request, 'sales_dashboard.html', {
        'today_total': today_total,
        'week_total': week_total,
        'month_total': month_total,
    })



@login_required
def customer_list(request):
    customers = CustomUser.objects.filter(is_staff=False)
    return render(request, 'customer_list.html', {'customers': customers})

@login_required
def customer_order_history(request, customer_id):
    customer = get_object_or_404(CustomUser, id=customer_id)
    orders = CheckoutOrder.objects.filter(user=customer)
    return render(request, 'customer_orders.html', {'customer': customer, 'orders': orders})

@login_required
def all_reservations(request):
    staff = StaffModel.objects.get(user=request.user)
    if staff.role != 'manager':
        return redirect('staff_login_redirect_view')

    reservations = Reservation.objects.all().order_by('-date')
    return render(request, 'all_reservations.html', {'reservations': reservations})



def landingpage(request):
    return render(request,'landing_page.html')

