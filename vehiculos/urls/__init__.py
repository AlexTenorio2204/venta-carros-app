from django.urls import include, path
from vehiculos.views import login_view, logout_view, registro_view, vehiculo_list

urlpatterns = [
    path("", vehiculo_list, name="inicio"),
    path("vehiculos/", include("vehiculos.urls.vehiculo_urls")),
    path("marcas/", include("vehiculos.urls.marca_urls")),
    path("caracteristicas/", include("vehiculos.urls.caracteristica_urls")),
    path("ventas/", include("vehiculos.urls.venta_urls")),
    path("cuenta/registro/", registro_view, name="registro"),
    path("cuenta/login/", login_view, name="login"),
    path("cuenta/logout/", logout_view, name="logout"),
]
