from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Task
from django.utils import timezone

def task_list(request):
    """Display all tasks"""
    tasks = Task.objects.all()
    
    # Filter by status if provided
    status_filter = request.GET.get('status')
    if status_filter:
        tasks = tasks.filter(status=status_filter)
    
    # Filter by priority if provided
    priority_filter = request.GET.get('priority')
    if priority_filter:
        tasks = tasks.filter(priority=priority_filter)
    
    context = {
        'tasks': tasks,
        'status_filter': status_filter,
        'priority_filter': priority_filter,
    }
    return render(request, 'taskapp/task_list.html', context)

def task_create(request):
    """Create a new task"""
    if request.method == 'POST':
        title = request.POST.get('title')
        description = request.POST.get('description', '')
        priority = request.POST.get('priority', 'medium')
        status = request.POST.get('status', 'pending')
        due_date = request.POST.get('due_date')
        
        if title:
            task = Task.objects.create(
                title=title,
                description=description,
                priority=priority,
                status=status,
                due_date=due_date if due_date else None
            )
            messages.success(request, 'Task created successfully!')
            return redirect('task_list')
        else:
            messages.error(request, 'Title is required!')
    
    return render(request, 'taskapp/task_form.html', {'action': 'Create'})

def task_update(request, pk):
    """Update an existing task"""
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        task.title = request.POST.get('title')
        task.description = request.POST.get('description', '')
        task.priority = request.POST.get('priority', 'medium')
        task.status = request.POST.get('status', 'pending')
        due_date = request.POST.get('due_date')
        task.due_date = due_date if due_date else None
        
        if task.title:
            task.save()
            messages.success(request, 'Task updated successfully!')
            return redirect('task_list')
        else:
            messages.error(request, 'Title is required!')
    
    return render(request, 'taskapp/task_form.html', {'task': task, 'action': 'Update'})

def task_delete(request, pk):
    """Delete a task"""
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Task deleted successfully!')
        return redirect('task_list')
    
    return render(request, 'taskapp/task_confirm_delete.html', {'task': task})

def task_toggle_status(request, pk):
    """Toggle task status between pending and completed"""
    task = get_object_or_404(Task, pk=pk)
    
    if task.status == 'completed':
        task.status = 'pending'
    else:
        task.status = 'completed'
    
    task.save()
    messages.success(request, f'Task marked as {task.get_status_display()}!')
    return redirect('task_list')

