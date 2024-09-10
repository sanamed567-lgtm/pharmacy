# In forms.py for 'invoices' app
from django import forms
from items.models import Item

class AddItemForm(forms.Form):
    item = forms.ModelChoiceField(queryset=Item.objects.all(), empty_label=None)
    quantity = forms.IntegerField(min_value=1)
    price = forms.DecimalField(min_value=0, max_digits=10, decimal_places=2, required=False)
