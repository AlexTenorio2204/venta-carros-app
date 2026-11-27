from django import forms
from vehiculos.models import Marca


class MarcaForm(forms.ModelForm):
    class Meta:
        model = Marca
        fields = ["nombre", "pais_origen", "sitio_web"]
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej. Toyota"}),
            "pais_origen": forms.TextInput(attrs={"class": "form-control", "placeholder": "Ej. Japón"}),
            "sitio_web": forms.URLInput(attrs={"class": "form-control", "placeholder": "https://..."}),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data["nombre"].strip()
        if len(nombre) < 2:
            raise forms.ValidationError("El nombre de la marca debe tener al menos 2 caracteres.")
        return nombre
