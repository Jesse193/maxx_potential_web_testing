from django.test import TestCase
from tasks.models import Task

class TaskIndexViewList(TestCase):
  @classmethod

  def setUpTestData(cls):
    Task.objects.create(title='Laundry', description='Do laundry')
    Task.objects.create(title='Dishes', description='Do dishes')
    Task.objects.create(title='Clean', description='Clean house')
    Task.objects.create(title='Walk Dog', description='Walk the dog')
  
  def test_view_url_exists(self):
    response = self.client.get('')
    self.assertEqual(response.status_code, 200)
