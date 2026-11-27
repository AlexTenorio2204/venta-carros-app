from django.urls import path
from vehiculos.views import (
    vehiculo_create,
    vehiculo_delete,
    vehiculo_detail,
    vehiculo_list,
    vehiculo_update,
)

urlpatterns = [
    path("", vehiculo_list, name="vehiculo_list"),
    path("crear/", vehiculo_create, name="vehiculo_create"),
    path("<int:pk>/", vehiculo_detail, name="vehiculo_detail"),
    path("<int:pk>/editar/", vehiculo_update, name="vehiculo_update"),
    path("<int:pk>/eliminar/", vehiculo_delete, name="vehiculo_delete"),
]
