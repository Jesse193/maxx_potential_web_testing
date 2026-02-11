from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render, redirect
from .models import Task
from django.db.models import Q
from django.core.exceptions import ValidationError

def tasks(request):
  errors = None
  if request.method == "POST":
    title = request.POST.get('title')
    description = request.POST.get('description')
    try:
      new_task = Task(title=title, description=description)
      new_task.full_clean()
      new_task.save()
      return redirect('tasks')
    except ValidationError as e:
      errors = e.message_dict

  tasks = Task.objects.all()
  template = loader.get_template('tasks.html')
 
  return render(request, 'tasks.html', {'tasks': tasks, 'errors': errors})

def delete(request, id):
  errors = None
  tasks = Task.objects.all()

  if not str(id).isdigit():
    errors={'ID': ["This id is not valid"]}
    return render(request, 'tasks.html', {'tasks': tasks, 'errors': errors})


  if request.method == "POST":
    try:
      task = Task.objects.get(id=id)
      task.delete()
      return redirect('tasks')
    except task.DoesNotExist:
      errors={'ID': ["This id doesn't exist"]}

  return render(request, 'tasks.html', {'tasks': tasks, 'errors': errors})

def patch(request, id):
  errors = None

  if request.method == "POST":
    try:
      task = Task.objects.get(id=id)
      
      task.completed = not task.completed

      task.save()
      return redirect('tasks')
    except task.DoesNotExist:
      errors={'ID': ["This id doesn't exist"]}

  tasks = Task.objects.all()
  
  return render(request, 'tasks.html', {'tasks': tasks, 'errors': errors})

def filter(request):
  q = request.GET.get('q', '')
  Task.objects.all()

  if q:
    words = q.split()
    query = Q()

    for word in words:
        query |= Q(title__icontains=word)
    tasks = Task.objects.filter(query)
  else:
    Task.objects.all()
    return redirect('tasks')

  return render(request, 'tasks.html', {'tasks': tasks})
