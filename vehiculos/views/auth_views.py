from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.models import Group
from django.shortcuts import redirect, render
from django.views.decorators.http import require_POST

from vehiculos.forms import RegistroUsuarioForm


def registro_view(request):
    if request.user.is_authenticated:
        return redirect("vehiculo_list")
    if request.method == "POST":
        form = RegistroUsuarioForm(request.POST)
        if form.is_valid():
            user = form.save()
            grupo_consultores, _ = Group.objects.get_or_create(name="consultores")
            user.groups.add(grupo_consultores)
            login(request, user)
            messages.success(request, f"Bienvenido {user.username}. Tu cuenta fue creada en el grupo consultores.")
            return redirect("vehiculo_list")
    else:
        form = RegistroUsuarioForm()
    return render(request, "vehiculos/auth/registro.html", {"form": form})


def login_view(request):
    if request.user.is_authenticated:
        return redirect("vehiculo_list")
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Sesión iniciada como {user.username}.")
            next_url = request.POST.get("next") or request.GET.get("next") or "vehiculo_list"
            return redirect(next_url)
    else:
        form = AuthenticationForm()
    return render(
        request,
        "vehiculos/auth/login.html",
        {"form": form, "next": request.GET.get("next", "")},
    )


@require_POST
def logout_view(request):
    logout(request)
    messages.info(request, "Has cerrado sesión correctamente.")
    return redirect("login")
