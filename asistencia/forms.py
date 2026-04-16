from django import forms

from .models import Asistencia


class AsistenciaForm(forms.ModelForm):
    class Meta:
        model = Asistencia
        fields = '__all__'
        widgets = {
            'nombre_completo': forms.TextInput(attrs={'placeholder': 'Nombre completo del estudiante'}),
            'documento': forms.TextInput(attrs={'placeholder': 'Numero de documento'}),
            'correo': forms.EmailInput(attrs={'placeholder': 'correo@ejemplo.com'}),
            'fecha_asistencia': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
            'hora_ingreso': forms.TimeInput(attrs={'type': 'time'}, format='%H:%M'),
            'hora_salida': forms.TimeInput(attrs={'type': 'time'}, format='%H:%M'),
            'observaciones': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Observaciones adicionales'}),
        }
        error_messages = {
            'nombre_completo': {
                'required': 'El nombre completo es obligatorio.',
                'max_length': 'El nombre completo no puede superar los 150 caracteres.',
            },
            'documento': {
                'required': 'El documento es obligatorio.',
                'max_length': 'El documento no puede superar los 50 caracteres.',
            },
            'correo': {
                'required': 'El correo es obligatorio.',
                'invalid': 'Ingresa un correo electronico valido.',
            },
            'fecha_asistencia': {
                'required': 'La fecha de asistencia es obligatoria.',
                'invalid': 'Ingresa una fecha valida.',
            },
            'hora_ingreso': {
                'required': 'La hora de ingreso es obligatoria.',
                'invalid': 'Ingresa una hora de ingreso valida.',
            },
            'hora_salida': {
                'required': 'La hora de salida es obligatoria.',
                'invalid': 'Ingresa una hora de salida valida.',
            },
            'presente': {
                'required': 'Debes indicar si el estudiante estuvo presente.',
            },
        }

    input_formats = {
        'fecha_asistencia': ['%Y-%m-%d'],
        'hora_ingreso': ['%H:%M'],
        'hora_salida': ['%H:%M'],
    }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['fecha_asistencia'].input_formats = self.input_formats['fecha_asistencia']
        self.fields['hora_ingreso'].input_formats = self.input_formats['hora_ingreso']
        self.fields['hora_salida'].input_formats = self.input_formats['hora_salida']
        self.fields['nombre_completo'].label = 'Nombre completo'
        self.fields['fecha_asistencia'].label = 'Fecha de asistencia'
        self.fields['hora_ingreso'].label = 'Hora de ingreso'
        self.fields['hora_salida'].label = 'Hora de salida'
        self.fields['presente'].label = 'Presente'
        self.fields['observaciones'].label = 'Observaciones'
