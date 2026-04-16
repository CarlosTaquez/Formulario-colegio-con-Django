from django.db import models


class Solicitud(models.Model):
    TIPO_ACADEMICA = 'academica'
    TIPO_ADMINISTRATIVA = 'administrativa'
    TIPO_TECNICA = 'tecnica'
    TIPO_OTRA = 'otra'

    TIPO_SOLICITUD_CHOICES = [
        (TIPO_ACADEMICA, 'Academica'),
        (TIPO_ADMINISTRATIVA, 'Administrativa'),
        (TIPO_TECNICA, 'Tecnica'),
        (TIPO_OTRA, 'Otra'),
    ]

    nombre = models.CharField(max_length=150)
    documento = models.CharField(max_length=50)
    correo = models.EmailField()
    telefono = models.IntegerField()
    tipo_solicitud = models.CharField(max_length=20, choices=TIPO_SOLICITUD_CHOICES)
    asunto = models.CharField(max_length=200)
    descripcion = models.TextField()
    fecha = models.DateField()
    archivo = models.FileField(blank=True, null=True, upload_to='archivos/')

    def __str__(self) -> str:
        return f'{self.nombre} - {self.tipo_solicitud}'
