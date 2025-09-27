
from django.urls import path
from . import views


urlpatterns = [
    path('orders_list/',views.order_list,name='orders_list')

]