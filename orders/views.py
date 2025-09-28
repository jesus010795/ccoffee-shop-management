from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView
from django.contrib.auth.mixins import LoginRequiredMixin

from orders.forms import OrderproductForm
from orders.models import Order, OrderProduct


class OrdersListView(LoginRequiredMixin, DetailView):
    template_name = "orders/my_order.html"
    login_url = "users:login"
    model = Order
    context_object_name = "order"
    # redirect_field_name = "products:index"

    def get_object(self):
        # order = Order.objects.filter(is_active=True, user=self.request.user).first()
        # print(order)
        return Order.objects.filter(is_active=True, user=self.request.user).first()


class CreateOrderView(LoginRequiredMixin, CreateView):
    template_name = "orders/create_order_product.html"
    form_class = OrderproductForm
    success_url = reverse_lazy("orders:my_order")

    def form_valid(self, form):
        order, _ = Order.objects.get_or_create(is_active=True, user=self.request.user)
        form.instance.order = order
        form.instance.quantity = 1
        form.save()
        return super().form_valid(form)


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
