from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import UserCreateView


app_name = "users"
urlpatterns = [
    path("", LoginView.as_view(template_name="users/login.html"), name="login"),
    path("logout/", LogoutView.as_view(next_page="products:index"), name="logout"),
    path("create/", UserCreateView.as_view(), name="create"),
]
