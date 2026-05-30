from django.db import models

# Create your models here.

class Producto(models.Model):
    codigo = models.CharField(primary_key=True, max_length=6)
    nombre = models.CharField(max_length=50)
    precio = models.DecimalField(max_digits=10, decimal_places=2)
    existencia =models.PositiveIntegerField(default=0)

    def __str__(self):
        texto = "{0} ({1})"
        return texto.format(self.nombre,self.precio,self.existencia)