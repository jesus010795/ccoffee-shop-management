from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import FormView
from .forms import ProductForm
from .models import Product


# Create your views here.
def index(request):
    products = Product.objects.all()
    context = {"products": products}
    return render(request, "products/index.html", context)


class FormView(FormView):
    template_name = "products/form_create.html"
    form_class = ProductForm
    succes_url = reverse_lazy("products:index")

    def form_valid(self, form):
        form.save()
        print(form.cleaned_data)
        return super().form_valid(form)
