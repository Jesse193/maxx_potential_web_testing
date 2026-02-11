from django.test import Client
from tasks.models import Task
from django.test import LiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class TaskPatchTest(LiveServerTestCase):
  def setUp(self):
    self.task1 = Task.objects.create(title='Laundry', description='Do laundry')

    self.browser = webdriver.Chrome()
    self.browser.implicitly_wait(10)

  def tearDown(self):
    self.browser.quit()

  def test_can_mark_task_completed(self):
    self.browser.get(self.live_server_url + '')

    self.assertIn('Tasks:', self.browser.page_source)
    self.assertIn('Title: Laundry', self.browser.page_source)

    patch_button = self.browser.find_element(By.ID, f"patch{self.task1.id}")

    patch_buttonn.click()

    self.assertEqual(self.task1.complete, True)
    
    