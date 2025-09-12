from django.urls import include, path
from .views import index, ProductCreateView, ProductListView


app_name = "products"
urlpatterns = [
    path("", ProductListView.as_view(), name="index"),
    path("create/", ProductCreateView.as_view(), name="create_product"),
]
