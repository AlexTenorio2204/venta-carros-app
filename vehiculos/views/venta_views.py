from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render

from vehiculos.forms import VentaForm
from vehiculos.models import Vehiculo, Venta


def _puede_gestionar_venta(user, venta):
    if user.is_superuser or user.groups.filter(name="administradores").exists():
        return True
    return venta.creado_por_id == user.id


def venta_list(request):
    ventas = Venta.objects.select_related("vehiculo", "vehiculo__marca", "creado_por").all()
    return render(request, "vehiculos/ventas/lista.html", {"ventas": ventas})


def venta_detail(request, pk):
    venta = get_object_or_404(Venta.objects.select_related("vehiculo", "vehiculo__marca", "creado_por"), pk=pk)
    puede_editar = request.user.is_authenticated and (
        request.user.has_perm("vehiculos.change_venta") and _puede_gestionar_venta(request.user, venta)
    )
    puede_eliminar = request.user.is_authenticated and (
        request.user.has_perm("vehiculos.delete_venta") and _puede_gestionar_venta(request.user, venta)
    )
    return render(
        request,
        "vehiculos/ventas/detalle.html",
        {
            "venta": venta,
            "puede_editar": puede_editar,
            "puede_eliminar": puede_eliminar,
        },
    )


@login_required
@permission_required("vehiculos.add_venta", raise_exception=True)
def venta_create(request):
    if request.method == "POST":
        form = VentaForm(request.POST)
        if form.is_valid():
            venta = form.save(commit=False)
            venta.creado_por = request.user
            venta.save()
            venta.vehiculo.estado = Vehiculo.Estado.VENDIDO
            venta.vehiculo.save(update_fields=["estado"])
            messages.success(request, "Venta registrada exitosamente.")
            return redirect("venta_list")
    else:
        form = VentaForm()
    return render(request, "vehiculos/ventas/formulario.html", {"form": form, "accion": "Registrar Venta"})


@login_required
@permission_required("vehiculos.change_venta", raise_exception=True)
def venta_update(request, pk):
    venta = get_object_or_404(Venta, pk=pk)
    if not _puede_gestionar_venta(request.user, venta):
        raise PermissionDenied("Solo el creador de la venta o un administrador puede editarla.")
    if request.method == "POST":
        form = VentaForm(request.POST, instance=venta)
        if form.is_valid():
            form.save()
            messages.success(request, "Venta actualizada exitosamente.")
            return redirect("venta_detail", pk=venta.pk)
    else:
        form = VentaForm(instance=venta)
    return render(request, "vehiculos/ventas/formulario.html", {"form": form, "accion": "Editar Venta"})


@login_required
@permission_required("vehiculos.delete_venta", raise_exception=True)
def venta_delete(request, pk):
    venta = get_object_or_404(Venta, pk=pk)
    if not _puede_gestionar_venta(request.user, venta):
        raise PermissionDenied("Solo el creador de la venta o un administrador puede eliminarla.")
    if request.method == "POST":
        venta.delete()
        messages.success(request, "Venta eliminada exitosamente.")
        return redirect("venta_list")
    return render(request, "vehiculos/ventas/confirmar_eliminar.html", {"venta": venta})
