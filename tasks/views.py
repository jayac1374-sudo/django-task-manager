from django.shortcuts import render, redirect
from .models import Task
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm

@login_required
def home(request):
    tasks = Task.objects.filter(user=request.user)
    return render(request, 'home.html', {'tasks': tasks})

@login_required
def add_task(request):
    if request.method == "POST":
        title = request.POST['title']
        description = request.POST['description']
        Task.objects.create(user=request.user, title=title, description=description)
        return redirect('home')

    return render(request, 'add_task.html')

@login_required
def delete_task(request, id):
    task = Task.objects.get(id=id, user=request.user)
    task.delete()
    return redirect('home')

@login_required
def edit_task(request, id):
    task = Task.objects.get(id=id, user=request.user)

    if request.method == "POST":
        task.title = request.POST['title']
        task.description = request.POST['description']
        task.save()
        return redirect('home')

    return render(request, 'edit_task.html', {'task': task})

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/accounts/login/')
    else:
        form = UserCreationForm()

    return render(request, 'registration/register.html', {'form': form})