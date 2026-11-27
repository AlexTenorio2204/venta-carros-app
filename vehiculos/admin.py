from django.contrib import admin
from vehiculos.models import Caracteristica, Marca, Vehiculo, Venta


@admin.register(Marca)
class MarcaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "pais_origen", "sitio_web", "creado_por")
    list_filter = ("pais_origen",)
    search_fields = ("nombre", "pais_origen")


@admin.register(Caracteristica)
class CaracteristicaAdmin(admin.ModelAdmin):
    list_display = ("nombre", "categoria", "creado_por")
    list_filter = ("categoria",)
    search_fields = ("nombre", "descripcion")


@admin.register(Vehiculo)
class VehiculoAdmin(admin.ModelAdmin):
    list_display = ("marca", "modelo", "anio", "precio", "estado", "fecha_ingreso", "creado_por")
    list_filter = ("estado", "marca", "anio")
    search_fields = ("modelo", "marca__nombre")
    filter_horizontal = ("caracteristicas",)


@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    list_display = ("id", "vehiculo", "cliente_nombre", "metodo_pago", "fecha_venta", "monto_final", "creado_por")
    list_filter = ("metodo_pago", "fecha_venta")
    search_fields = ("cliente_nombre", "cliente_email", "vehiculo__modelo")
