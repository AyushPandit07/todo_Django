from django.shortcuts import render
from django.http import HttpResponse
from django.shortcuts import redirect 
from .models import Task
# Create your views here.
def addTask(request):
   task=request.POST['task']
   Task.objects.create(title=task)
   return redirect("home")