
from django.shortcuts import render
from todo.models import Task    



def home(request):
    tasks=Task.objects.filter(completed=False ).order_by('-created_at')
    
    comp_tasks=Task.objects.filter(completed=True)  

    
    context={
        'tasks':tasks,
        'completed_tasks':comp_tasks
        
        }
    return render(request, 'home.html', context)