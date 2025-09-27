from django.urls import path
from . import views
urlpatterns = [
    path('checkout/<int:id>/',views.checkout,name='checkout'),
    path('success-page/', views.payment_success, name='payment_success'),
    path('my_orders/', views.my_orders, name='my_orders'),
]

