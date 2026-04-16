from django import forms

from .models import Solicitud


class SolicitudForm(forms.ModelForm):
    class Meta:
        model = Solicitud
        fields = '__all__'
        widgets = {
            'nombre': forms.TextInput(attrs={'placeholder': 'Nombre completo'}),
            'documento': forms.TextInput(attrs={'placeholder': 'Numero de documento'}),
            'correo': forms.EmailInput(attrs={'placeholder': 'correo@ejemplo.com'}),
            'telefono': forms.NumberInput(attrs={'placeholder': 'Numero de telefono'}),
            'asunto': forms.TextInput(attrs={'placeholder': 'Asunto de la solicitud'}),
            'descripcion': forms.Textarea(attrs={'rows': 5, 'placeholder': 'Describe la solicitud'}),
            'fecha': forms.DateInput(attrs={'type': 'date'}, format='%Y-%m-%d'),
        }
        error_messages = {
            'nombre': {
                'required': 'El nombre es obligatorio.',
                'max_length': 'El nombre no puede superar los 150 caracteres.',
            },
            'documento': {
                'required': 'El documento es obligatorio.',
                'max_length': 'El documento no puede superar los 50 caracteres.',
            },
            'correo': {
                'required': 'El correo es obligatorio.',
                'invalid': 'Ingresa un correo electronico valido.',
            },
            'telefono': {
                'required': 'El telefono es obligatorio.',
                'invalid': 'Ingresa un numero de telefono valido.',
            },
            'tipo_solicitud': {
                'required': 'Debes seleccionar un tipo de solicitud.',
            },
            'asunto': {
                'required': 'El asunto es obligatorio.',
                'max_length': 'El asunto no puede superar los 200 caracteres.',
            },
            'descripcion': {
                'required': 'La descripcion es obligatoria.',
            },
            'fecha': {
                'required': 'La fecha es obligatoria.',
                'invalid': 'Ingresa una fecha valida.',
            },
            'archivo': {
                'invalid': 'El archivo seleccionado no es valido.',
            },
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['fecha'].input_formats = ['%Y-%m-%d']
        self.fields['tipo_solicitud'].label = 'Tipo de solicitud'
