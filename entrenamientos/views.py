from django.shortcuts import render, get_object_or_404, redirect
from .models import Atleta, RegistroRutina
from .forms import RutinaForm

# La vista que ya tenías
def lista_atletas(request):
    todos_los_atletas = Atleta.objects.all()
    return render(request, 'entrenamientos/lista_atletas.html', {'atletas': todos_los_atletas})

# LA NUEVA VISTA: El perfil individual
def perfil_atleta(request, atleta_id):
    # Buscamos al atleta por su ID, si no existe marcamos error 404
    atleta = get_object_or_404(Atleta, id=atleta_id)
    # Traemos todo su historial ordenado por fecha (el más reciente primero)
    historial = RegistroRutina.objects.filter(atleta=atleta).order_by('-fecha_entrenamiento')

    # Lógica para guardar un nuevo entrenamiento
    if request.method == 'POST':
        form = RutinaForm(request.POST)
        if form.is_valid():
            nueva_rutina = form.save(commit=False)
            nueva_rutina.atleta = atleta # Asignamos la rutina a este atleta en específico
            nueva_rutina.save()
            return redirect('perfil_atleta', atleta_id=atleta.id) # Recargamos la página
    else:
        form = RutinaForm() # Formulario vacío si solo está viendo la página

    contexto = {
        'atleta': atleta, 
        'historial': historial, 
        'form': form
    }
    return render(request, 'entrenamientos/perfil_atleta.html', contexto)