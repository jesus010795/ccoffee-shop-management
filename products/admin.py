from django.contrib import admin
from .models import Product


class ProductModelAdmin(admin.ModelAdmin):
    model = Product
    list_display = ["name", "price", "pub_date"]
    search_fields = ["name"]


admin.site.register(Product, ProductModelAdmin)
