from django.shortcuts import redirect, render

from .forms import AsistenciaForm


def asistencia_form(request):
    if request.method == 'POST':
        form = AsistenciaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('asistencia_confirmacion')
    else:
        form = AsistenciaForm()

    return render(request, 'asistencia/asistencia_form.html', {'form': form})


def asistencia_confirmacion(request):
    return render(request, 'asistencia/asistencia_confirmacion.html')
