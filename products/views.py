from django.shortcuts import render
from django.views.generic import FormView
from .forms import ProductForm


# Create your views here.
def index(request):
    return render(request, "products/index.html")


class FormView(FormView):
    template_name = "products/form_create.html"
    form_class = ProductForm
