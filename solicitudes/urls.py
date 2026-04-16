from django.urls import path

from . import views

urlpatterns = [
    path('', views.solicitud_form, name='solicitud_form'),
    path('confirmacion/', views.solicitud_confirmacion, name='solicitud_confirmacion'),
]
