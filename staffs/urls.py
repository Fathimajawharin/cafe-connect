from django.urls import path
from . import views
from django.urls import path
from .views import staff_login_view, staff_logout_view

urlpatterns = [ 
    path('manager/', views.manager_dashboard, name='manager_dashboard'),
    path('delivery/', views.delivery_dashboard, name='delivery_dashboard'),
    path('order/<int:order_id>/update/', views.update_order_status, name='update_order_status'),
    path('assign-staff/<int:order_id>/', views.assign_staff_to_order, name='assign_staff'),
    path('logout/', staff_logout_view, name='staff_logout'),
    path('login/', staff_login_view, name='staff_login'),
    path('', views.staff_login_redirect_view, name='staff_login_redirect_view'),
]   
