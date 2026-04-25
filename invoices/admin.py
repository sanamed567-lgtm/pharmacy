from django.contrib import admin
from django.utils.html import format_html
from .models import Invoice, InvoiceItem
from .forms import AddItemForm, DoctorSearchForm
from items.models import Item
from django import forms
from django.shortcuts import render
from django.urls import reverse
from django.db.models import F
from django.contrib.admin.widgets import ForeignKeyRawIdWidget

class InvoiceItemInlineForm(forms.ModelForm):
    class Meta:
        model = InvoiceItem
        fields = ['item', 'quantity']  # Remove 'price' from fields if it's not in the model

class InvoiceItemInline(admin.TabularInline):
    model = InvoiceItem
    form = InvoiceItemInlineForm
    extra = 1
    fields = ('item', 'quantity', 'price', 'item_total_amount',)
    autocomplete_fields = ('item',)
    readonly_fields = ('item_total_amount',)

    class Media:
        js = (
            'custom_admin.js',
            'invoices.js'
        )
    def item_total_amount(self, instance):
        try:
            if instance.item and instance.price:
                return instance.price * instance.quantity
            return 0
        except Exception as e:
            pass

    item_total_amount.short_description = 'Item Total Amount'

@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    inlines = [InvoiceItemInline]
    form = DoctorSearchForm
    list_display = ('id', 'doctor', 'date', 'get_total_amount', 'print_invoice_link','print_company_invoice_link', 'print_thermal_invoice_link')
    list_filter = ('doctor',)
    search_fields = ('id', 'doctor__name')
    date_hierarchy = 'date'
    readonly_fields = ('get_total_amount',)

    def get_total_amount(self, obj):
        return obj.calculate_total_amount()

    get_total_amount.short_description = 'Total Amount'

    def print_invoice_link(self, obj):
        url = reverse('print_invoice', args=[obj.pk])
        return format_html('<a href="{}" class="button">Invoice</a>', url)
    
    def print_company_invoice_link(self, obj):
        url = reverse('print_company_invoice_view', args=[obj.pk])
        return format_html('<a href="{}" class="button">Company Invoice</a>', url)
    
    def print_thermal_invoice_link(self, obj):
        url = reverse('print_thermal_invoice_view', args=[obj.pk])
        return format_html('<a href="{}" class="button">Small Invoice</a>', url)

    print_invoice_link.allow_tags = True
    print_invoice_link.short_description = 'Invoice'

    print_company_invoice_link.allow_tags = True
    print_company_invoice_link.short_description = 'Company Invoice'

    print_thermal_invoice_link.allow_tags = True
    print_thermal_invoice_link.short_description = 'Small Invoice'

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)

    def add_item_to_invoice(self, request, obj):
        if request.method == 'POST':
            form = AddItemForm(request.POST)
            if form.is_valid():
                item_id = form.cleaned_data['item']
                quantity = form.cleaned_data['quantity']
                price = form.cleaned_data['price']
                item_instance = Item.objects.get(pk=item_id)
                total_amount = price * quantity
                if item_instance.quantity >= quantity:
                    InvoiceItem.objects.create(invoice=obj, item=item_instance, quantity=quantity, price=price, total_amount=total_amount)
                    # Update the stock in the database
                    item_instance.quantity -= quantity
                    item_instance.save()
                    self.message_user(request, "Item added successfully.")
                    return
                else:
                    self.message_user(request, f"Insufficient stock for item: {item_instance.name}. Stock available: {item_instance.quantity}", level='ERROR')
        else:
            form = AddItemForm()
        return render(request, 'invoices/add_item_form.html', {'form': form})

    def change_view(self, request, object_id, form_url='', extra_context=None):
        extra_context = extra_context or {}
        extra_context['add_item_form'] = self.add_item_to_invoice(request, self.get_object(request, object_id))
        return super().change_view(request, object_id, form_url, extra_context=extra_context)
