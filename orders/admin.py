from django.contrib import admin
from .models import Product, Order, RefundRequest

# Register your models here.
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'in_stock')
    search_fields = ('name', 'category')

class OrderAdmin(admin.ModelAdmin):
    list_display = ('user', 'product_name', 'amount', 'status', 'carrier', 'tracking_number',)

class RefundRequestAdmin(admin.ModelAdmin):
    list_display = ('order', 'user', 'reason', 'status', 'created_at')
    list_filter = ('status',)
    search_fields = ('order__product_name', 'user__username', 'reason')



admin.site.register(Product, ProductAdmin)
admin.site.register(Order, OrderAdmin)
admin.site.register(RefundRequest)
