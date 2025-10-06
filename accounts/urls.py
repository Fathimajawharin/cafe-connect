# accounts/urls.py

from django.urls import path
from .views import signup_view,login_page,home,logout_view,admin_login,admin_dashboard,admin_logout,block_user,unblock_user,profile_view
from .views import add_staff_view,staff_list_view,block_staff_user,unblock_staff_user
from django.contrib.auth.views import LogoutView
from . import views



urlpatterns = [
    path('',views.landingpage,name='landing_page'),
    path('signup/', signup_view, name='signup'),
    path('login/',login_page , name='login'),
    path('home/',home,name='home'),
    path('logout/',logout_view,name='logout'),
    path('adminlogin/',admin_login,name='adminlogin'),
    path('admindashboard/',admin_dashboard,name='admindashboard'),
    path('adminlogout/',admin_logout,name='adminlogout'),
    path('block_user/<int:id>/',block_user,name='block_user'),
    path('unblock_user/<int:id>/',unblock_user,name='unblock_user'),
    path('profile/', profile_view, name='profile'),
    path('add/', add_staff_view, name='add_staff'),
    path('list/', staff_list_view, name='staff_list'),
    path('staff/<int:id>/block/', block_staff_user, name='block_staff'),
    path('staff/<int:id>/unblock/',unblock_staff_user, name='unblock_staff'),
    # path('logout/', LogoutView.as_view(next_page='staff_login'), name='logout'),
    path('sales-dashboard/', views.sales_dashboard, name='sales_dashboard'),
    path('customers/<int:customer_id>/orders/', views.customer_order_history, name='customer_order_history'),
    path('customers/', views.customer_list, name='customer_list'),

 
]


