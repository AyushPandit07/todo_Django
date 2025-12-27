from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import redirect 
from .models import Task
from django.shortcuts import get_object_or_404

# Create your views here.
def addTask(request):
   task=request.POST['task']
   Task.objects.create(title=task)
   return redirect("home")

def mark_as_done(request, id):
    task=get_object_or_404(Task, id=id)
    task.completed = True
    task.save()
    return redirect("home")

def mark_as_undone(request, id):
    task=get_object_or_404(Task, id=id)
    task.completed = False
    task.save()
    return redirect("home")

def editTask(request, id):
    task=get_object_or_404(Task, id=id)
    if request.method == "POST":
        task.title = request.POST['task']
        task.save()
        return redirect("home")
    context = {
        'task': task
    }
    return render(request, 'editTask.html', context)
def deleteTask(request, id):
    task=get_object_or_404(Task, id=id)
    task.delete()
    return redirect("home")