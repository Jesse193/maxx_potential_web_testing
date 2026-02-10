from django.test import TestCase
from django.test import Client
from tasks.models import Task

class TaskIndexViewList(TestCase):
  @classmethod

  def setUp(self):
    task1 = Task.objects.create(title='Laundry', description='Do laundry')
    task1.save()
    task2 = Task.objects.create(title='Dishes', description='Do dishes')
    task3 = Task.objects.create(title='Clean', description='Clean house')
    task4 = Task.objects.create(title='Walk Dog', description='Walk the dog')
  
  def test_view_url_exists(self):
    response = self.client.get('')
    self.assertEqual(response.status_code, 200)

  def test_view_index_list_all_tasks(self):
    c = Client()
    response = c.get("/")

    self.assertContains(response, 'Tasks:')
    self.assertContains(response, 'Title: Laundry')
    self.assertContains(response, 'Description: Do laundry')
    self.assertContains(response, 'Completed: False')

    self.assertContains(response, 'Title: Dishes')
    self.assertContains(response, 'Description: Do dishes')
    self.assertContains(response, 'Completed: False')

    self.assertContains(response, 'Title: Clean')
    self.assertContains(response, 'Description: Clean house')
    self.assertContains(response, 'Completed: False')

    self.assertContains(response, 'Title: Walk Dog')
    self.assertContains(response, 'Description: Walk the dog')
    self.assertContains(response, 'Completed: False')




    
