from django.test import Client
from tasks.models import Task
from django.test import LiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import pytest

class TaskDestroyTest(LiveServerTestCase):
  def setUp(self):
    self.task1 = Task.objects.create(title='Laundry', description='Do laundry')

    self.browser = webdriver.Chrome()
    self.browser.implicitly_wait(10)

  def tearDown(self):
    self.browser.quit()
  
  def test_can_destroy_new_task(self):
    self.browser.get(self.live_server_url + '')

    self.assertIn('Tasks:', self.browser.page_source)
    self.assertIn('Title: Laundry', self.browser.page_source)

    delete_button = self.browser.find_element(By.ID, f"delete{self.task1.id}")

    delete_button.click()

    assert "Laundry" not in self.browser.page_source

  def test_attempt_destroy_invalid_task_id(self):
    self.browser.get(self.live_server_url + '')

    self.assertIn('Tasks:', self.browser.page_source)
    self.assertIn('Title: Laundry', self.browser.page_source)

    with pytest.raises(ValueError, match="Field 'id' expected a number but got 'SomeInvlaidID'"):
      Task.objects.filter(id="SomeInvlaidID").delete()




    
