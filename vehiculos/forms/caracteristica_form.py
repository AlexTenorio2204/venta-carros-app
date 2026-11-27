from django import forms
from vehiculos.models import Caracteristica


class CaracteristicaForm(forms.ModelForm):
    class Meta:
        model = Caracteristica
        fields = ["nombre", "categoria", "descripcion"]
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "categoria": forms.Select(attrs={"class": "form-select"}),
            "descripcion": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }

    def clean_nombre(self):
        nombre = self.cleaned_data["nombre"].strip()
        if len(nombre) < 3:
            raise forms.ValidationError("El nombre de la característica debe tener al menos 3 caracteres.")
        return nombre
