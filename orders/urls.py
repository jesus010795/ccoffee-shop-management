from django.urls import path
from .views import CreateOrderView, OrdersListView


app_name = "orders"
urlpatterns = [
    path("my_order/", OrdersListView.as_view(), name="my_order"),
    path("add_product/", CreateOrderView.as_view(), name="add_product"),
]
