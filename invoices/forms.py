# In forms.py for 'invoices' app
from django import forms
from items.models import Item
from doctors.models import Doctor
from django_select2.forms import ModelSelect2Widget
from .models import Invoice
from django_select2 import forms as s2forms

class AddItemForm(forms.Form):
    item = forms.ModelChoiceField(queryset=Item.objects.all(), empty_label=None)
    quantity = forms.IntegerField(min_value=1)
    price = forms.DecimalField(min_value=0, max_digits=10, decimal_places=2, required=False)


class DoctorWidget(s2forms.ModelSelect2Widget):
    search_fields = [
        "name__icontains",
    ]
class DoctorSearchForm(forms.ModelForm):
    class Meta:
        model = Invoice
        fields = "__all__"
        widgets = {
            "doctor":DoctorWidget
        }