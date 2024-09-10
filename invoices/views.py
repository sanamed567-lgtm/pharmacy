from django.shortcuts import render
from django.http import HttpResponse
from .models import Invoice

def print_invoice(request, invoice_id):
    try:
        # Retrieve the invoice object
        invoice = Invoice.objects.get(pk=invoice_id)
        # Render a printable version of the invoice (e.g., a PDF or HTML template)
        # Replace 'invoice_print.html' with the actual template name
        rendered_content = render(request, 'invoice.html', {'invoice': invoice})
        # Return the rendered content as an HttpResponse object
        return HttpResponse(rendered_content)
    except Exception as e:
        import traceback
        traceback.print_exc()
        print("Error:", e)
        # Handle exceptions appropriately
        return HttpResponse("An error occurred while generating the invoice.")
