from django.urls import path
from .views import OrdersListView


app_name = "orders"
urlpatterns = [
    path("my_order/", OrdersListView.as_view(), name="my_order"),
]
