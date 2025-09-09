from django.db import models


# Create your models here.
class Products(models.Model):
    name = models.TextField(max_length=50, verbose_name="Nombre")
    description = models.TextField(max_length=150, verbose_name="Descripcion")
    price = models.DecimalField(max_digits=6, decimal_places=2, verbose_name="Precio")
    available = models.BooleanField(verbose_name="Disponible")
    image = models.ImageField(
        upload_to="logos", null=True, blank=True, verbose_name="Imagen"
    )

    def __str__(self):
        return self.name
