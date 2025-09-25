from django.contrib import admin
from orders.models import Order, OrderProduct


class OrderProductInline(admin.TabularInline):
    model = OrderProduct
    extra = 0


class OrdersModelAdmin(admin.ModelAdmin):
    model = Order
    inlines = [OrderProductInline]


admin.site.register(Order, OrdersModelAdmin)
# Register your models here.
