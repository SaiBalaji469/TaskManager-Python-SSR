from django.shortcuts import render, redirect, get_object_or_404

from .models import Task

# Create your views here.

def task_list(request):

    filetr_type = request.GET.get("filter")

    if filetr_type == 'pending':
        tasks = Task.objects.filter(status=False)
    elif filetr_type == 'success':
        tasks = Task.objects.filter(status=True)
    else:
        tasks = Task.objects.all().order_by("-created_at")

    return render(request, 'task/task_list.html', {"tasks": tasks})


def add_task(request):
    if request.method == 'POST':
       title = request.POST.get('title')
       description = request.POST.get('description')
       Task.objects.create(title=title, description=description)
    
    return redirect('task_list')


def update_task(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description')

        task.title = title
        task.description = description

        task.save()
        return redirect('task_list')

    return render(request, 'task/update.html', {'task':task})


def delete_task(request, id):
    task = get_object_or_404(Task, id=id)
    task.delete()
    return redirect('task_list')


def toggle_task(request, id):
    task = get_object_or_404(Task, id=id)
    
    # if task.status:
    #     task.status = False
    # else:
    #     task.status = True
    
    task.status = not task.status
    task.save()

    return redirect('task_list')


