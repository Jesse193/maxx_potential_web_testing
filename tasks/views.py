from django.http import HttpResponse
from django.template import loader
from django.shortcuts import render, redirect
from .models import Task

def tasks(request):
  if request.method == "POST":
    title = request.POST.get('title')
    description = request.POST.get('description')
    new_task = Task(title=title, description=description)
    new_task.save()
    return redirect('tasks')

  tasks = Task.objects.all().values()
  template = loader.get_template('tasks.html')
  context = {
    'tasks': tasks,
  }

  return HttpResponse(template.render(context, request))