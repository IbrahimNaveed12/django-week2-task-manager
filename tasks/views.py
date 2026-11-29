from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm


# Redirect root URL to task list
def home(request):
    return redirect('task_list')


# READ: display all tasks with optional search and status filtering
def task_list(request):
    tasks = Task.objects.all().order_by('-created')
    q = request.GET.get('q', '').strip()
    status = request.GET.get('status', '').strip()

    # Search filter by title
    if q:
        tasks = tasks.filter(title__icontains=q)

    # Status filter: done or pending
    if status == 'done':
        tasks = tasks.filter(done=True)
    elif status == 'pending':
        tasks = tasks.filter(done=False)

    return render(request, 'tasks/task_list.html', {
        'tasks': tasks,
        'q': q,
        'status': status,
    })


# CREATE: add a new task
def task_create(request):
    form = TaskForm(request.POST or None, request.FILES or None)
    if form.is_valid():
        form.save()
        return redirect('task_list')
    return render(request, 'tasks/task_form.html', {
        'form': form,
        'heading': 'New Task',
    })


# UPDATE: edit an existing task
def task_update(request, id):
    task = get_object_or_404(Task, id=id)
    form = TaskForm(request.POST or None, request.FILES or None, instance=task)
    if form.is_valid():
        form.save()
        return redirect('task_list')
    return render(request, 'tasks/task_form.html', {
        'form': form,
        'heading': 'Edit Task',
        'task': task,
    })


# DELETE: remove a task with confirmation
def task_delete(request, id):
    task = get_object_or_404(Task, id=id)
    if request.method == 'POST':
        task.delete()
        return redirect('task_list')
    return render(request, 'tasks/task_confirm_delete.html', {
        'task': task,
    })
