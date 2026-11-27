from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied
from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect, render

from vehiculos.forms import MarcaForm
from vehiculos.models import Marca


def _puede_gestionar_marca(user, marca):
    if user.is_superuser or user.groups.filter(name="administradores").exists():
        return True
    return marca.creado_por_id == user.id


def marca_list(request):
    marcas = Marca.objects.all()
    return render(request, "vehiculos/marcas/lista.html", {"marcas": marcas})


def marca_detail(request, pk):
    marca = get_object_or_404(Marca, pk=pk)
    vehiculos = marca.vehiculos.all()
    puede_editar = request.user.is_authenticated and (
        request.user.has_perm("vehiculos.change_marca") and _puede_gestionar_marca(request.user, marca)
    )
    puede_eliminar = request.user.is_authenticated and (
        request.user.has_perm("vehiculos.delete_marca") and _puede_gestionar_marca(request.user, marca)
    )
    return render(
        request,
        "vehiculos/marcas/detalle.html",
        {
            "marca": marca,
            "vehiculos": vehiculos,
            "puede_editar": puede_editar,
            "puede_eliminar": puede_eliminar,
        },
    )


@login_required
@permission_required("vehiculos.add_marca", raise_exception=True)
def marca_create(request):
    if request.method == "POST":
        form = MarcaForm(request.POST)
        if form.is_valid():
            marca = form.save(commit=False)
            marca.creado_por = request.user
            marca.save()
            messages.success(request, "Marca creada exitosamente.")
            return redirect("marca_list")
    else:
        form = MarcaForm()
    return render(request, "vehiculos/marcas/formulario.html", {"form": form, "accion": "Nueva Marca"})


@login_required
@permission_required("vehiculos.change_marca", raise_exception=True)
def marca_update(request, pk):
    marca = get_object_or_404(Marca, pk=pk)
    if not _puede_gestionar_marca(request.user, marca):
        raise PermissionDenied("Solo el creador del registro o un administrador puede editar esta marca.")
    if request.method == "POST":
        form = MarcaForm(request.POST, instance=marca)
        if form.is_valid():
            form.save()
            messages.success(request, "Marca actualizada exitosamente.")
            return redirect("marca_detail", pk=marca.pk)
    else:
        form = MarcaForm(instance=marca)
    return render(request, "vehiculos/marcas/formulario.html", {"form": form, "accion": "Editar Marca"})


@login_required
@permission_required("vehiculos.delete_marca", raise_exception=True)
def marca_delete(request, pk):
    marca = get_object_or_404(Marca, pk=pk)
    if not _puede_gestionar_marca(request.user, marca):
        raise PermissionDenied("Solo el creador del registro o un administrador puede eliminar esta marca.")
    if request.method == "POST":
        try:
            marca.delete()
            messages.success(request, "Marca eliminada exitosamente.")
            return redirect("marca_list")
        except ProtectedError:
            messages.error(request, "No se puede eliminar la marca porque tiene vehículos asociados.")
            return redirect("marca_detail", pk=marca.pk)
    return render(request, "vehiculos/marcas/confirmar_eliminar.html", {"marca": marca})
