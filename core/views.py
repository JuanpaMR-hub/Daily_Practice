from django.shortcuts import render
from .models import Registro
from .forms import RegistroForm


def home(request):
    registros = Registro.objects.all()
    if request.method == 'POST':
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()

    else:
        form = RegistroForm()


    context={
        'registros' : registros,
        'form':form
    }
    return render(request,'home.html',context)
