from django import forms
from vehiculos.models import Venta


class VentaForm(forms.ModelForm):
    class Meta:
        model = Venta
        fields = ["vehiculo", "cliente_nombre", "cliente_email", "metodo_pago", "fecha_venta", "monto_final"]
        widgets = {
            "vehiculo": forms.Select(attrs={"class": "form-select"}),
            "cliente_nombre": forms.TextInput(attrs={"class": "form-control"}),
            "cliente_email": forms.EmailInput(attrs={"class": "form-control"}),
            "metodo_pago": forms.Select(attrs={"class": "form-select"}),
            "fecha_venta": forms.DateInput(attrs={"class": "form-control", "type": "date"}),
            "monto_final": forms.NumberInput(attrs={"class": "form-control", "step": "0.01", "min": "0.01"}),
        }

    def clean_monto_final(self):
        monto = self.cleaned_data.get("monto_final")
        if monto is not None and monto <= 0:
            raise forms.ValidationError("El monto final de venta debe ser mayor que cero.")
        return monto
