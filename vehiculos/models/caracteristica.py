from django.conf import settings
from django.db import models
from django.urls import reverse


class Caracteristica(models.Model):
    class Categoria(models.TextChoices):
        SEGURIDAD = "SEGURIDAD", "Seguridad"
        CONFORT = "CONFORT", "Confort"
        TECNOLOGIA = "TECNOLOGIA", "Tecnología"
        RENDIMIENTO = "RENDIMIENTO", "Rendimiento"

    nombre = models.CharField(max_length=100, unique=True)
    categoria = models.CharField(
        max_length=20,
        choices=Categoria.choices,
        default=Categoria.CONFORT,
    )
    descripcion = models.TextField(blank=True)
    creado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="caracteristicas_creadas",
    )

    class Meta:
        ordering = ["categoria", "nombre"]
        verbose_name = "Característica"
        verbose_name_plural = "Características"

    def __str__(self):
        return f"{self.nombre} [{self.get_categoria_display()}]"

    def get_absolute_url(self):
        return reverse("caracteristica_detail", kwargs={"pk": self.pk})
