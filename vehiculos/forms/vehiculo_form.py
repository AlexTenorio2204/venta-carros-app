from django import forms
from vehiculos.models import Vehiculo


class VehiculoForm(forms.ModelForm):
    class Meta:
        model = Vehiculo
        fields = ["marca", "modelo", "anio", "precio", "estado", "fecha_ingreso", "caracteristicas"]
        widgets = {
            "marca": forms.Select(attrs={"class": "form-select"}),
            "modelo": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej. Corolla Cross"}),
            "anio": forms.NumberInput(attrs={"class": "form-control", "min": 1980, "max": 2030}),
            "precio": forms.NumberInput(attrs={"class": "form-control", "step": "0.01", "min": "0.01"}),
            "estado": forms.Select(attrs={"class": "form-select"}),
            "fecha_ingreso": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "caracteristicas": forms.CheckboxSelectMultiple(),
        }

    def clean_precio(self):
        precio = self.cleaned_data.get("precio")
        if precio is not None and precio <= 0:
            raise forms.ValidationError("El precio del vehículo debe ser mayor a $0.00.")
        return precio

    def clean_anio(self):
        anio = self.cleaned_data.get("anio")
        if anio is not None and (anio < 1980 or anio > 2030):
            raise forms.ValidationError("Ingrese un año válido entre 1980 y 2030.")
        return anio
