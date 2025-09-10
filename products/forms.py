from django import forms
from .models import Products


class ProductForm(forms.Form):
    name = forms.CharField(max_length=50, label="Nombre")
    description = forms.CharField(max_length=150, label="Descripcion")
    price = forms.DecimalField(max_digits=6, decimal_places=2, label="Precio")
    available = forms.BooleanField(initial=True, label="Disponible", required=True)
    image = forms.ImageField(label="Imagen", required=False)

    def save(self):
        Products.objects.create(
            name=self.cleaned_data["name"],
            description=self.cleaned_data["description"],
            price=self.cleaned_data["price"],
            available=self.cleaned_data["available"],
            image=self.cleaned_data["image"],
        )
