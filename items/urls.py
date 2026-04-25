from django.urls import path
from . import views

app_name = 'items'

urlpatterns = [
    path('warehouse/', views.warehouse_stock, name='warehouse_stock'),
]
