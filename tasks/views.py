from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TaskForm, RegisterForm

def register(request):
    if request.method=='POST':
        form=RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form=RegisterForm()
    return render(request,'registration/register.html',{'form':form})

@login_required
def home(request):
    q=request.GET.get('q','')
    tasks=Task.objects.filter(title__icontains=q)
    return render(request,'tasks/home.html',{'tasks':tasks,'q':q})

@login_required
def create_task(request):
    if request.method=='POST':
        form=TaskForm(request.POST, request.FILES)
        if form.is_valid():
            task=form.save(commit=False)
            task.user=request.user
            task.save()
            return redirect('home')
    else:
        form=TaskForm()
    return render(request,'tasks/create_task.html',{'form':form})

@login_required
def delete_task(request, pk):
    task=get_object_or_404(Task, pk=pk)
    if task.user != request.user:
        return redirect('home')
    if request.method=='POST':
        task.delete()
        return redirect('home')
    return render(request,'tasks/confirm_delete.html',{'task':task})
