from django import forms
from .models import RegistroRutina

class RutinaForm(forms.ModelForm):
    class Meta:
        model = RegistroRutina
        fields = ['ejercicio', 'peso_levantado_kg', 'series', 'repeticiones'] # <-- AGREGADO
        widgets = {
            'ejercicio': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ej. Sentadilla Libre'}),
            'peso_levantado_kg': forms.NumberInput(attrs={'class': 'form-control'}),
            'series': forms.NumberInput(attrs={'class': 'form-control'}), # <-- ESTILO AÑADIDO
            'repeticiones': forms.NumberInput(attrs={'class': 'form-control'}),
        }