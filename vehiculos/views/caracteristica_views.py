from django.contrib import messages
from django.contrib.auth.decorators import login_required, permission_required
from django.core.exceptions import PermissionDenied
from django.shortcuts import get_object_or_404, redirect, render

from vehiculos.forms import CaracteristicaForm
from vehiculos.models import Caracteristica


def _puede_gestionar_caracteristica(user, caracteristica):
    if user.is_superuser or user.groups.filter(name="administradores").exists():
        return True
    return caracteristica.creado_por_id == user.id


def caracteristica_list(request):
    caracteristicas = Caracteristica.objects.all()
    return render(request, "vehiculos/caracteristicas/lista.html", {"caracteristicas": caracteristicas})


def caracteristica_detail(request, pk):
    caracteristica = get_object_or_404(Caracteristica, pk=pk)
    vehiculos = caracteristica.vehiculos.select_related("marca").all()
    puede_editar = request.user.is_authenticated and (
        request.user.has_perm("vehiculos.change_caracteristica")
        and _puede_gestionar_caracteristica(request.user, caracteristica)
    )
    puede_eliminar = request.user.is_authenticated and (
        request.user.has_perm("vehiculos.delete_caracteristica")
        and _puede_gestionar_caracteristica(request.user, caracteristica)
    )
    return render(
        request,
        "vehiculos/caracteristicas/detalle.html",
        {
            "caracteristica": caracteristica,
            "vehiculos": vehiculos,
            "puede_editar": puede_editar,
            "puede_eliminar": puede_eliminar,
        },
    )


@login_required
@permission_required("vehiculos.add_caracteristica", raise_exception=True)
def caracteristica_create(request):
    if request.method == "POST":
        form = CaracteristicaForm(request.POST)
        if form.is_valid():
            caracteristica = form.save(commit=False)
            caracteristica.creado_por = request.user
            caracteristica.save()
            messages.success(request, "Característica creada exitosamente.")
            return redirect("caracteristica_list")
    else:
        form = CaracteristicaForm()
    return render(
        request,
        "vehiculos/caracteristicas/formulario.html",
        {"form": form, "accion": "Nueva Característica"},
    )


@login_required
@permission_required("vehiculos.change_caracteristica", raise_exception=True)
def caracteristica_update(request, pk):
    caracteristica = get_object_or_404(Caracteristica, pk=pk)
    if not _puede_gestionar_caracteristica(request.user, caracteristica):
        raise PermissionDenied("Solo el creador o un administrador puede editar esta característica.")
    if request.method == "POST":
        form = CaracteristicaForm(request.POST, instance=caracteristica)
        if form.is_valid():
            form.save()
            messages.success(request, "Característica actualizada exitosamente.")
            return redirect("caracteristica_detail", pk=caracteristica.pk)
    else:
        form = CaracteristicaForm(instance=caracteristica)
    return render(
        request,
        "vehiculos/caracteristicas/formulario.html",
        {"form": form, "accion": "Editar Característica"},
    )


@login_required
@permission_required("vehiculos.delete_caracteristica", raise_exception=True)
def caracteristica_delete(request, pk):
    caracteristica = get_object_or_404(Caracteristica, pk=pk)
    if not _puede_gestionar_caracteristica(request.user, caracteristica):
        raise PermissionDenied("Solo el creador o un administrador puede eliminar esta característica.")
    if request.method == "POST":
        caracteristica.delete()
        messages.success(request, "Característica eliminada exitosamente.")
        return redirect("caracteristica_list")
    return render(
        request,
        "vehiculos/caracteristicas/confirmar_eliminar.html",
        {"caracteristica": caracteristica},
    )
