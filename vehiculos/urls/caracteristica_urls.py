from django.urls import path
from vehiculos.views import (
    caracteristica_create,
    caracteristica_delete,
    caracteristica_detail,
    caracteristica_list,
    caracteristica_update,
)

urlpatterns = [
    path("", caracteristica_list, name="caracteristica_list"),
    path("crear/", caracteristica_create, name="caracteristica_create"),
    path("<int:pk>/", caracteristica_detail, name="caracteristica_detail"),
    path("<int:pk>/editar/", caracteristica_update, name="caracteristica_update"),
    path("<int:pk>/eliminar/", caracteristica_delete, name="caracteristica_delete"),
]
