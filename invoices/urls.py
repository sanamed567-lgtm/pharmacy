from django.urls import path
from .views import print_invoice

urlpatterns = [
    # Other URL patterns
    path('invoices/<int:invoice_id>/print/', print_invoice, name='print_invoice'),
]
