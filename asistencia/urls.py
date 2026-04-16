from django.urls import path

from . import views

urlpatterns = [
    path('', views.asistencia_form, name='asistencia_form'),
    path('confirmacion/', views.asistencia_confirmacion, name='asistencia_confirmacion'),
]
