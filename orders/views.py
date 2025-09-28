from django.shortcuts import render
from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin

from orders.models import Order


class OrdersListView(LoginRequiredMixin, DetailView):
    login_url = "users:login"
    model = Order
    context_object_name = "order"
    # redirect_field_name = "products:index"

    def get_object(self):
        user = self.request.user
        return Order.objects.filter(is_active=True, user=user).first()


# Create your views here.
# def get_object(self):
#         my_order = Order.objects.filter(is_active=True).first()
#         order_product = my_order.orderproduct_set.all()
#         print(order_product)
#         # print(order_product.user.username)
#         for item in order_product:
#             print(item.product.name)
#             print(item.product.price)
#         return Order.objects.filter(is_active=True).first()
