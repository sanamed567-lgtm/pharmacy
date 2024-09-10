from django.contrib import admin

# Register your models here.
# In admin.py for 'doctor' app
from django.contrib import admin
from .models import Doctor

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'contact_number')
    search_fields = ('name',)
