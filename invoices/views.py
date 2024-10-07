from django.shortcuts import render
from django.http import HttpResponse
from .models import Invoice

def print_invoice(request, invoice_id):
    try:
        print("estimate")
        # Retrieve the invoice object
        invoice = Invoice.objects.get(pk=invoice_id)
        total_quantity = sum(item.quantity for item in invoice.invoiceitem_set.all())
        total_amount = sum(item.quantity * item.price for item in invoice.invoiceitem_set.all())
        doctor = invoice.doctor
        
        context = {
            'invoice': invoice,
            'total_quantity': total_quantity,
            'total_amount': total_amount,
            'doctor': doctor
        }
        
        # Render the content using the combined context
        rendered_content = render(request, 'invoice.html', context)
        
        # Return the rendered content as an HttpResponse object
        return HttpResponse(rendered_content)
    
    except Exception as e:
        import traceback
        traceback.print_exc()
        print("Error:", e)
        # Handle exceptions appropriately
        return HttpResponse("An error occurred while generating the invoice.")

def print_company_invoice_view(request, invoice_id):
    try:
        print("company")
        # Retrieve the invoice object
        invoice = Invoice.objects.get(pk=invoice_id)
        # Render a printable version of the invoice (e.g., a PDF or HTML template)
        # Replace 'invoice_print.html' with the actual template name
        total_quantity = sum(item.quantity for item in invoice.invoiceitem_set.all())
        total_amount = sum(item.quantity * item.price for item in invoice.invoiceitem_set.all())
        doctor = invoice.doctor
        
        context = {
            'invoice': invoice,
            'total_quantity': total_quantity,
            'total_amount': total_amount,
            'doctor': doctor
        }
        rendered_content = render(request, 'company_invoice.html', context)
        # Return the rendered content as an HttpResponse object
        return HttpResponse(rendered_content)
    except Exception as e:
        import traceback
        traceback.print_exc()
        print("Error:", e)
        # Handle exceptions appropriately
        return HttpResponse("An error occurred while generating the invoice.")

def print_thermal_invoice_view(request, invoice_id):
    try:
        print("thermal")
        # Retrieve the invoice object
        invoice = Invoice.objects.get(pk=invoice_id)
        total_quantity = sum(item.quantity for item in invoice.invoiceitem_set.all())
        total_amount = sum(item.quantity * item.price for item in invoice.invoiceitem_set.all())
        doctor = invoice.doctor
        
        context = {
            'invoice': invoice,
            'total_quantity': total_quantity,
            'total_amount': total_amount,
            'doctor': doctor
        }
        
        # Render the content using the combined context
        rendered_content = render(request, 'print_thermal_invoice.html', context)
        
        # Return the rendered content as an HttpResponse object
        return HttpResponse(rendered_content)
    
    except Exception as e:
        import traceback
        traceback.print_exc()
        print("Error:", e)
        # Handle exceptions appropriately
        return HttpResponse("An error occurred while generating the invoice.")
