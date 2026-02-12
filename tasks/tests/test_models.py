from django.test import TestCase
from tasks.models import Task
from django.core.exceptions import ValidationError

class TaskModelTest(TestCase):
  @classmethod

  def setUpTestData(self):
    self.task1 = Task.objects.create(title='Laundry', description='Do laundry')
    self.task2 = Task.objects.create(title='Clean', description='Clean up')
    self.task3 = Task.objects.create(title='Dog', description='Walk dog', completed=True)
  
  #Title
  def test_title_label(self):
    field_label = self.task1._meta.get_field('title').verbose_name
    self.assertEqual(field_label, 'title')
  
  def test_title_max_length(self):
    max_length = self.task1._meta.get_field('title').max_length
    self.assertEqual(max_length, 50)

  def test_task_title(self):
    self.assertEqual(self.task1.title, "Laundry")

  def test_task_tile_cant_be_too_long(self):
    self.task4 = Task(title='this is a very very very very very very very long title', description='short description')
    
    with self.assertRaises(ValidationError):
      self.task4.full_clean()

  def test_task_tile_cant_be_blank(self):
    self.task4 = Task(title='', description='some description')
    
    with self.assertRaises(ValidationError):
      self.task4.full_clean()

  def test_task_title_cant_have_special_chars(self):
    self.task4 = Task(title='$!@%!', description='some description')

    with self.assertRaises(ValidationError):
      self.task4.full_clean()

  #Description
  def test_description_label(self):
    field_label = self.task1._meta.get_field('description').verbose_name
    self.assertEqual(field_label, 'description')

  def test_description_max_length(self):
    max_length = self.task1._meta.get_field('description').max_length
    self.assertEqual(max_length, 100)
  
  def test_task_description(self):
    self.assertEqual(self.task1.description, "Do laundry")
  
  def test_task_description_cant_be_too_long(self):
    self.task4 = Task(title="this is a short title", description='this is a very very very very very very very very very very very very very very very very very long title')
    
    with self.assertRaises(ValidationError):
      self.task4.full_clean()
      
  def test_task_description_cant_be_blank(self):
    self.task4 = Task(title='some title', description='')
    
    with self.assertRaises(ValidationError):
      self.task4.full_clean()

  def test_task_description_cant_have_special_chars(self):
    self.task4 = Task(title='some title', description='$!@%!')
    
    with self.assertRaises(ValidationError):
      self.task4.full_clean()

  #Completion status
  def test_completed_label(self):
    field_label = self.task1._meta.get_field('completed').verbose_name
    self.assertEqual(field_label, 'completed')
  
  def test_completed_default(self):
    self.assertEqual(self.task1.completed, False)

  def test_task_can_be_set_completed(self):
    self.task1.completed = True
    self.assertEqual(self.task1.completed, True)





    