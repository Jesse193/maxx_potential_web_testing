from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render, redirect
from .models import Task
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