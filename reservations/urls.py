from django.urls import path
from . import views

urlpatterns = [
    path('make/', views.make_reservation, name='make_reservation'),
    path('my/', views.my_reservations, name='my_reservations'),
    path('cancel/<int:id>/', views.cancel_reservation, name='cancel_reservation'),
    path('all/', views.all_reservations, name='all_reservations'),
]
