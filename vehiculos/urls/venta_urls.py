from django.urls import path
from vehiculos.views import venta_create, venta_delete, venta_detail, venta_list, venta_update

urlpatterns = [
    path("", venta_list, name="venta_list"),
    path("crear/", venta_create, name="venta_create"),
    path("<int:pk>/", venta_detail, name="venta_detail"),
    path("<int:pk>/editar/", venta_update, name="venta_update"),
    path("<int:pk>/eliminar/", venta_delete, name="venta_delete"),
]
