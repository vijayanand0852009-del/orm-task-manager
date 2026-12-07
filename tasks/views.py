from django.shortcuts import render, redirect, get_object_or_404
from .models import Task

def task_list(request):
    # CREATE: Add a new task via ORM
    if request.method == 'POST':
        title = request.POST.get('title')
        if title:
            Task.objects.create(title=title)
        return redirect('task_list')

    # READ: Fetch all tasks ordered by newest first via ORM
    tasks = Task.objects.all().order_by('-created_at')
    return render(request, 'tasks/task_list.html', {'tasks': tasks})

def toggle_task(request, pk):
    # UPDATE: Toggle completion status via ORM
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')

def delete_task(request, pk):
    # DELETE: Remove record via ORM
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('task_list')