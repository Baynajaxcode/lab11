from django.shortcuts import render, redirect
from .models import Person

def index(request):
    persons = Person.objects.all()
    return render(request, 'index.html', {'persons': persons})

def form_view(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        age = request.POST.get('age')

        Person.objects.create(
            name=name,
            age=age
        )

        return redirect('/')

    return render(request, 'form.html')