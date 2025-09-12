from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic.edit import FormView
from django.views.generic import ListView
from django.utils import timezone
from .forms import ProductForm
from .models import Product


# Create your views here.
def index(request):
    products = Product.objects.all().order_by("-id")
    context = {"products": products}
    for product in products:
        print(product.image)

    return render(request, "products/index.html", context)


class ProductListView(ListView):
    model = Product
    paginate_by = 100
    context_object_name = "products"


class ProductCreateView(FormView):
    template_name = "products/form_create.html"
    form_class = ProductForm
    success_url = reverse_lazy("products:index")

    def form_valid(self, form):
        form.save()
        # print(form.cleaned_data)
        return super().form_valid(form)
