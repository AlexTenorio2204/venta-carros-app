from django.conf import settings
from django.db import models
from django.urls import reverse


class Marca(models.Model):
    nombre = models.CharField(max_length=100, unique=True)
    pais_origen = models.CharField(max_length=80)
    sitio_web = models.URLField(blank=True)
    creado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="marcas_creadas",
    )

    class Meta:
        ordering = ["nombre"]
        verbose_name = "Marca"
        verbose_name_plural = "Marcas"

    def __str__(self):
        return f"{self.nombre} ({self.pais_origen})"

    def get_absolute_url(self):
        return reverse("marca_detail", kwargs={"pk": self.pk})
