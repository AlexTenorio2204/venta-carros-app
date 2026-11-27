from django.conf import settings
from django.db import models
from django.urls import reverse

from vehiculos.models.vehiculo import Vehiculo


class Venta(models.Model):
    class MetodoPago(models.TextChoices):
        CONTADO = "CONTADO", "Contado"
        CREDITO = "CREDITO", "Crédito directo / bancario"
        TRANSFERENCIA = "TRANSFERENCIA", "Transferencia bancaria"

    vehiculo = models.ForeignKey(
        Vehiculo,
        on_delete=models.PROTECT,
        related_name="ventas",
    )
    cliente_nombre = models.CharField(max_length=120)
    cliente_email = models.EmailField()
    metodo_pago = models.CharField(
        max_length=20,
        choices=MetodoPago.choices,
        default=MetodoPago.CONTADO,
    )
    fecha_venta = models.DateField()
    monto_final = models.DecimalField(max_digits=12, decimal_places=2)
    creado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="ventas_registradas",
    )

    class Meta:
        ordering = ["-fecha_venta", "-id"]
        verbose_name = "Venta"
        verbose_name_plural = "Ventas"

    def __str__(self):
        return f"Venta #{self.pk} - {self.vehiculo} a {self.cliente_nombre}"

    def get_absolute_url(self):
        return reverse("venta_detail", kwargs={"pk": self.pk})
