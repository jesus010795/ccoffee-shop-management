from django.forms import ModelForm
from orders.models import OrderProduct


class OrderproductForm(ModelForm):
    class Meta:
        model = OrderProduct
        fields = ["product"]
