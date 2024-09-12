# In models.py for 'invoices' app
from typing import Iterable
from django.db import models
from doctors.models import Doctor
from items.models import Item

class Invoice(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE)
    items = models.ManyToManyField(Item, through='InvoiceItem')
    date = models.DateField(auto_now_add=True)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    def calculate_total_amount(self):
        return sum(item.price * item.quantity for item in self.invoiceitem_set.all())

class InvoiceItem(models.Model):
    invoice = models.ForeignKey(Invoice, on_delete=models.CASCADE)
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField(default=1)
    price = models.DecimalField(max_digits=10, decimal_places=2)


    # def save(self, *args, **kwargs) -> None:
    #     instance = super().save(*args, **kwargs)
    #     print(self.quantity)
    #     self.item.quantity = self.item.quantity - self.quantity
    #     self.item.save()
