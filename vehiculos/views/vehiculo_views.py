from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from vehiculos.forms import VehiculoForm
from vehiculos.models import Vehiculo


def _puede_gestionar_vehiculo(user, vehiculo):
    if user.is_superuser or user.groups.filter(name="administradores").exists():
        return True
    return vehiculo.creado_por_id == user.id


def vehiculo_list(request):
    vehiculos = Vehiculo.objects.select_related("marca", "creado_por").prefetch_related("caracteristicas").all()
    estado = request.GET.get("estado", "")
    if estado:
        vehiculos = vehiculos.filter(estado=estado)
    return render(
        request,
        "vehiculos/vehiculos/lista.html",
        {
            "vehiculos": vehiculos,
            "estado_actual": estado,
            "estados": Vehiculo.Estado.choices,
        },
    )


def vehiculo_detail(request, pk):
    vehiculo = get_object_or_404(
        Vehiculo.objects.select_related("marca", "creado_por").prefetch_related("caracteristicas"),
        pk=pk,
    )
    ventas = vehiculo.ventas.all()
    puede_editar = request.user.is_authenticated and (
        request.user.has_perm("vehiculos.change_vehiculo") and _puede_gestionar_vehiculo(request.user, vehiculo)
    )
    puede_eliminar = request.user.is_authenticated and (
        request.user.has_perm("vehiculos.delete_vehiculo") and _puede_gestionar_vehiculo(request.user, vehiculo)
    )
    return render(
        request,
        "vehiculos/vehiculos/detalle.html",
        {
            "vehiculo": vehiculo,
            "ventas": ventas,
            "puede_editar": puede_editar,
            "puede_eliminar": puede_eliminar,
        },
    )


@login_required
@permission_required("vehiculos.add_vehiculo", raise_exception=True)
def vehiculo_create(request):
    if request.method == "POST":
        form = VehiculoForm(request.POST)
        if form.is_valid():
            vehiculo = form.save(commit=False)
            vehiculo.creado_por = request.user
            vehiculo.save()
            form.save_m2m()
            messages.success(request, "Vehículo registrado exitosamente.")
            return redirect("vehiculo_list")
    else:
        form = VehiculoForm()
    return render(request, "vehiculos/vehiculos/formulario.html", {"form": form, "accion": "Registrar Vehículo"})


@login_required
@permission_required("vehiculos.change_vehiculo", raise_exception=True)
def vehiculo_update(request, pk):
    vehiculo = get_object_or_404(Vehiculo, pk=pk)
    if not _puede_gestionar_vehiculo(request.user, vehiculo):
        raise PermissionDenied("Solo el usuario que creó este vehículo o un administrador puede editarlo.")
    if request.method == "POST":
        form = VehiculoForm(request.POST, instance=vehiculo)
        if form.is_valid():
            form.save()
            messages.success(request, "Vehículo actualizado exitosamente.")
            return redirect("vehiculo_detail", pk=vehiculo.pk)
    else:
        form = VehiculoForm(instance=vehiculo)
    return render(request, "vehiculos/vehiculos/formulario.html", {"form": form, "accion": "Editar Vehículo"})


@login_required
@permission_required("vehiculos.delete_vehiculo", raise_exception=True)
def vehiculo_delete(request, pk):
    vehiculo = get_object_or_404(Vehiculo, pk=pk)
    if not _puede_gestionar_vehiculo(request.user, vehiculo):
        raise PermissionDenied("Solo el usuario que creó este vehículo o un administrador puede eliminarlo.")
    if request.method == "POST":
        try:
            vehiculo.delete()
            messages.success(request, "Vehículo eliminado exitosamente.")
            return redirect("vehiculo_list")
        except ProtectedError:
            messages.error(request, "No se puede eliminar este vehículo porque tiene ventas registradas.")
            return redirect("vehiculo_detail", pk=vehiculo.pk)
    return render(request, "vehiculos/vehiculos/confirmar_eliminar.html", {"vehiculo": vehiculo})
