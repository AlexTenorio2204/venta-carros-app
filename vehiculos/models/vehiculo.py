from django.conf import settings
from django.db import models
from django.urls import reverse

from vehiculos.models.caracteristica import Caracteristica
from vehiculos.models.marca import Marca


class Vehiculo(models.Model):
    class Estado(models.TextChoices):
        DISPONIBLE = "DISPONIBLE", "Disponible"
        RESERVADO = "RESERVADO", "Reservado"
        VENDIDO = "VENDIDO", "Vendido"

    marca = models.ForeignKey(
        Marca,
        on_delete=models.PROTECT,
        related_name="vehiculos",
    )
    modelo = models.CharField(max_length=100)
    anio = models.PositiveIntegerField(verbose_name="Año")
    precio = models.DecimalField(max_digits=12, decimal_places=2)
    estado = models.CharField(
        max_length=15,
        choices=Estado.choices,
        default=Estado.DISPONIBLE,
    )
    fecha_ingreso = models.DateField()
    caracteristicas = models.ManyToManyField(
        Caracteristica,
        blank=True,
        related_name="vehiculos",
    )
    creado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="vehiculos_creados",
    )

    class Meta:
        ordering = ["-anio", "marca__nombre", "modelo"]
        verbose_name = "Vehículo"
        verbose_name_plural = "Vehículos"

    def __str__(self):
        return f"{self.marca.nombre} {self.modelo} ({self.anio})"

    def get_absolute_url(self):
        return reverse("vehiculo_detail", kwargs={"pk": self.pk})
