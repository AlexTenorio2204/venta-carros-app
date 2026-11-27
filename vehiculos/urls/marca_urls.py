from django.urls import path
from vehiculos.views import marca_create, marca_delete, marca_detail, marca_list, marca_update

urlpatterns = [
    path("", marca_list, name="marca_list"),
    path("crear/", marca_create, name="marca_create"),
    path("<int:pk>/", marca_detail, name="marca_detail"),
    path("<int:pk>/editar/", marca_update, name="marca_update"),
    path("<int:pk>/eliminar/", marca_delete, name="marca_delete"),
]
