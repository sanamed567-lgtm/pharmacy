from invoices.views import print_invoice,print_company_invoice_view,print_thermal_invoice_view
from django.urls import path,include
"""medicine_inventory URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('invoices/<int:invoice_id>/print/', print_invoice, name='print_invoice'),
    path('invoices//<int:invoice_id>/print', print_company_invoice_view, name='print_company_invoice_view'),
    path('invoices//<int:invoice_id>/print/thermal', print_thermal_invoice_view, name='print_thermal_invoice_view'),
    path('items/', include('items.urls')),
    path('inventory/', include('items.urls')),
    path('select2/', include('django_select2.urls')),
]
