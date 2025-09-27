from django.urls import path
from . import views

urlpatterns = [
    path('', views.financial_dashboard, name='financial_dashboard'),
    path('add-expense/', views.add_expense, name='add_expense'),
    path('invoice/<int:order_id>/', views.invoice_view, name='invoice_view'),

]
