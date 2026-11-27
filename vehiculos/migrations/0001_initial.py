from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name="Marca",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nombre", models.CharField(max_length=100, unique=True)),
                ("pais_origen", models.CharField(max_length=80)),
                ("sitio_web", models.URLField(blank=True)),
                (
                    "creado_por",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name="marcas_creadas",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
            options={
                "verbose_name": "Marca",
                "verbose_name_plural": "Marcas",
                "ordering": ["nombre"],
            },
        ),
        migrations.CreateModel(
            name="Caracteristica",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("nombre", models.CharField(max_length=100, unique=True)),
                (
                    "categoria",
                    models.CharField(
                        choices=[
                            ("SEGURIDAD", "Seguridad"),
                            ("CONFORT", "Confort"),
                            ("TECNOLOGIA", "Tecnología"),
                            ("RENDIMIENTO", "Rendimiento"),
                        ],
                        default="CONFORT",
                        max_length=20,
                    ),
                ),
                ("descripcion", models.TextField(blank=True)),
                (
                    "creado_por",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name="caracteristicas_creadas",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
            ],
            options={
                "verbose_name": "Característica",
                "verbose_name_plural": "Características",
                "ordering": ["categoria", "nombre"],
            },
        ),
        migrations.CreateModel(
            name="Vehiculo",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("modelo", models.CharField(max_length=100)),
                ("anio", models.PositiveIntegerField(verbose_name="Año")),
                ("precio", models.DecimalField(decimal_places=2, max_digits=12)),
                (
                    "estado",
                    models.CharField(
                        choices=[
                            ("DISPONIBLE", "Disponible"),
                            ("RESERVADO", "Reservado"),
                            ("VENDIDO", "Vendido"),
                        ],
                        default="DISPONIBLE",
                        max_length=15,
                    ),
                ),
                ("fecha_ingreso", models.DateField()),
                (
                    "caracteristicas",
                    models.ManyToManyField(
                        blank=True,
                        related_name="vehiculos",
                        to="vehiculos.caracteristica",
                    ),
                ),
                (
                    "creado_por",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name="vehiculos_creados",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
                (
                    "marca",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.PROTECT,
                        related_name="vehiculos",
                        to="vehiculos.marca",
                    ),
                ),
            ],
            options={
                "verbose_name": "Vehículo",
                "verbose_name_plural": "Vehículos",
                "ordering": ["-anio", "marca__nombre", "modelo"],
            },
        ),
        migrations.CreateModel(
            name="Venta",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("cliente_nombre", models.CharField(max_length=120)),
                ("cliente_email", models.EmailField(max_length=254)),
                (
                    "metodo_pago",
                    models.CharField(
                        choices=[
                            ("CONTADO", "Contado"),
                            ("CREDITO", "Crédito directo / bancario"),
                            ("TRANSFERENCIA", "Transferencia bancaria"),
                        ],
                        default="CONTADO",
                        max_length=20,
                    ),
                ),
                ("fecha_venta", models.DateField()),
                ("monto_final", models.DecimalField(decimal_places=2, max_digits=12)),
                (
                    "creado_por",
                    models.ForeignKey(
                        blank=True,
                        null=True,
                        on_delete=django.db.models.deletion.SET_NULL,
                        related_name="ventas_registradas",
                        to=settings.AUTH_USER_MODEL,
                    ),
                ),
                (
                    "vehiculo",
                    models.ForeignKey(
                        on_delete=django.db.models.deletion.PROTECT,
                        related_name="ventas",
                        to="vehiculos.vehiculo",
                    ),
                ),
            ],
            options={
                "verbose_name": "Venta",
                "verbose_name_plural": "Ventas",
                "ordering": ["-fecha_venta", "-id"],
            },
        ),
    ]
