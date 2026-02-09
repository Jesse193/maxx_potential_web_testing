from django.http import HttpResponse
from django.template import loader
from .models import Task

def tasks(request):
  template = loader.get_template('tasks.html')
  return HttpResponse(template.render())