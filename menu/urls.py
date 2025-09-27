
from django.urls import path
from . import views



urlpatterns = [
   
    path('add_menu/',views.add_menu,name='add_menu'),
    path('menu_list/',views.menu_list,name='menu_list'),
    path('edit_menu/<int:id>/',views.edit_menu,name='edit_menu'),
]