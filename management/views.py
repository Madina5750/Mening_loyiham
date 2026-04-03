from django.shortcuts import render, redirect
from .models import Ishchi, Material
from .forms import IshchiForm, MaterialForm

def asosiy_sahifa(request):
    if request.method == "POST":
        if 'ishchi_qoshish' in request.POST:
            form = IshchiForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('/')
        elif 'material_qoshish' in request.POST:
            form = MaterialForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('/')

    ishchilar = Ishchi.objects.all()
    materiallar = Material.objects.all()
    i_form = IshchiForm()
    m_form = MaterialForm()
    
    return render(request, 'index.html', {
        'ishchilar': ishchilar, 
        'materiallar': materiallar,
        'i_form': i_form,
        'm_form': m_form
    })
def ishchi_ochirish(request, pk):
    ishchi = Ishchi.objects.get(id=pk)
    ishchi.delete()
    return redirect('/')

def material_ochirish(request, pk):
    material = Material.objects.get(id=pk)
    material.delete()
    return redirect('/')
