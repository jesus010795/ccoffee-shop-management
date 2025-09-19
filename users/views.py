from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.forms import UserCreationForm


# Create your views here.
class UserCreateView(CreateView):
    model = UserCreationForm
    template_name = "users/create.html"
    reverse_lazy = "users:login"
