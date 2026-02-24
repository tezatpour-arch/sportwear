# apps/orders/admin.py
from django.contrib import admin
from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'quantity',
        'status',
        'delivery_date',
        'created_at',
    )
    list_filter = ('status',)
    search_fields = ('title',)