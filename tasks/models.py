from django.db import models
from django.core.exceptions import ValidationError

class Task(models.Model):
  title = models.CharField(max_length=50, null=False, blank=False)
  description = models.CharField(max_length=100, null=False, blank=False)
  completed = models.BooleanField(default=False)

  def clean(self):
    if self.title and not self.title.strip():
      raise ValidationError({'title': "Title can't be blank"})

    if self.description and not self.description.strip():
      raise ValidationError({'description': "Description can't be blank"})
