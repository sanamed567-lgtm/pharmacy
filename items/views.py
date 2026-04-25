from django.shortcuts import render
from .forms import ItemForm
from .models import Item


def warehouse_stock(request):
    form = ItemForm(request.POST or None)
    success_message = ''

    if request.method == 'POST':
        if form.is_valid():
            form.save()
            success_message = 'Item added successfully.'
            form = ItemForm()

    items = Item.objects.all()
    return render(request, 'items/warehouse.html', {
        'form': form,
        'items': items,
        'success_message': success_message,
    })
