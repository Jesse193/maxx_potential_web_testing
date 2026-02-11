from django.test import Client
from tasks.models import Task
from django.test import LiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class TaskPatchTest(LiveServerTestCase):
  def setUp(self):
    self.task1 = Task.objects.create(title='Laundry', description='Do laundry')
    self.task2 = Task.objects.create(title='Clean', description='Clean up', completed=True)


    self.browser = webdriver.Chrome()
    self.browser.implicitly_wait(10)

  def tearDown(self):
    self.browser.quit()

  def test_can_mark_task_completed(self):
    self.browser.get(self.live_server_url + '')

    self.assertIn('Tasks:', self.browser.page_source)
    self.assertIn('Title: Laundry', self.browser.page_source)
    self.assertIn('Completed: False', self.browser.page_source)


    patch_button = self.browser.find_element(By.ID, f"markcomplete{self.task1.id}")

    patch_button.click()

    self.assertIn('Title: Laundry <br>Description: Do laundry <br>Completed: True', self.browser.page_source)
    
    
  def test_can_mark_task_incomplete(self):
    self.browser.get(self.live_server_url + '')
    

    self.assertIn('Title: Clean', self.browser.page_source)
    self.assertIn('Completed: True', self.browser.page_source)
    

    self.browser.implicitly_wait(10)
    
    patch_button = self.browser.find_element(By.ID, f"markincomplete{self.task2.id}")

    patch_button.click()

    self.assertIn('Title: Clean <br>Description: Clean up <br>Completed: False', self.browser.page_source)

