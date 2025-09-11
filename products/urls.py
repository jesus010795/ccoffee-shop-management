from django.urls import include, path
from .views import index, FormView


app_name = "products"
urlpatterns = [
    path("", index, name="index"),
    # path("create/", FormView.as_view(), name="create_product"),
]
