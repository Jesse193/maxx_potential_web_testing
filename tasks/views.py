from django.http import HttpResponse
from django.template import loader
from .models import Task

def tasks(request):
  tasks = Task.objects.all().values()
  template = loader.get_template('tasks.html')
  context = {
    'tasks': tasks,
  }
  return HttpResponse(template.render(context, request))