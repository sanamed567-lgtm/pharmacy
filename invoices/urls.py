from django.urls import path
from .views import print_invoice,print_company_invoice_view,print_thermal_invoice_view

urlpatterns = [
    # Other URL patterns
    # path('invoices/<int:invoice_id>/print/', print_invoice, name='print_invoice'),
    # path('invoices//<int:invoice_id>/print', print_company_invoice_view, name='print_company_invoice_view'),
    # path('invoices//<int:invoice_id>/print', print_thermal_invoice_view, name='print_thermal_invoice_view'),

]
