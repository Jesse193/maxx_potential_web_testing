from django.test import TestCase
from tasks.models import Task
from django.core.exceptions import ValidationError

class TaskModelTest(TestCase):
  @classmethod

  def setUpTestData(cls):
    Task.objects.create(title='Laundry', description='Do laundry')
  
  #Title
  def test_title_label(self):
    task = Task.objects.get(id=1)
    field_label = task._meta.get_field('title').verbose_name
    self.assertEqual(field_label, 'title')
  
  def test_title_max_length(self):
    task = Task.objects.get(id=1)
    max_length = task._meta.get_field('title').max_length
    self.assertEqual(max_length, 50)

  def test_task_title(self):
    task = Task.objects.get(id=1)
    self.assertEqual(task.title, "Laundry")

  def test_task_tile_cant_be_too_long(self):
    task2 = Task(title='this is a very very very very very very very long title', description='short description')
    
    with self.assertRaises(ValidationError):
      task2.full_clean()

  #Description
  def test_description_label(self):
    task = Task.objects.get(id=1)
    field_label = task._meta.get_field('description').verbose_name
    self.assertEqual(field_label, 'description')

  def test_description_max_length(self):
    task = Task.objects.get(id=1)
    max_length = task._meta.get_field('description').max_length
    self.assertEqual(max_length, 100)
  
  def test_task_description(self):
    task = Task.objects.get(id=1)
    self.assertEqual(task.description, "Do laundry")
  
  def test_task_description_cant_be_too_long(self):
    task2 = Task(title="this is a short title", description='this is a very very very very very very very very very very very very very very very very very long title')
    
    with self.assertRaises(ValidationError):
      task2.full_clean()

  #Completion status
  def test_completed_label(self):
    task = Task.objects.get(id=1)
    field_label = task._meta.get_field('completed').verbose_name
    self.assertEqual(field_label, 'completed')
  
  def test_completed_default(self):
    task = Task.objects.get(id=1)
    self.assertEqual(task.completed, False)


    