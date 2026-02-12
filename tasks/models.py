from django.db import models
from django.core.exceptions import ValidationError
from django.core.validators import RegexValidator

class Task(models.Model):
  title = models.CharField(max_length=50, null=False, blank=False)
  description = models.CharField(max_length=100, null=False, blank=False)
  completed = models.BooleanField(default=False)

  def clean(self):
    bad_chars = ['@', '!', '#', '$', '%']
    if self.title and not self.title.strip():
      raise ValidationError({'title': "Title can't be blank"})

    if self.description and not self.description.strip():
      raise ValidationError({'description': "Description can't be blank"})

    if any(char in self.title for char in bad_chars):
      raise ValidationError({'title': "Title can't contain special characters"})

    if any(char in self.description for char in bad_chars):
      raise ValidationError({'description': "Description can't contain special characters"})