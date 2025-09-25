from django.shortcuts import render
from django.views.generic import ListView, DetailView

from orders.models import Order


class OrdersListView(DetailView):
    model = Order
    context_object_name = "order"

    def get_object(self):
        # print(self.context)
        return Order.objects.filter(is_active=True).first()


# Create your views here.
