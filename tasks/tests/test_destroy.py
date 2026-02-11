from django.test import Client
from tasks.models import Task
from django.test import LiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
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

    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertIn('Title: Laundry\nDescription: Do laundry\nCompleted: False', tasks_text)

    delete_button = self.browser.find_element(By.ID, f"delete{self.task1.id}")

    delete_button.click()

    WebDriverWait(self.browser, 1).until_not(
      EC.presence_of_element_located((By.ID, "Dishes"))
    )

    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertNotIn('Title: Laundry\nDescription: Do laundry\nCompleted: False', tasks_text)


  def test_attempt_destroy_invalid_task_id(self):
    self.browser.get(self.live_server_url + '')

    self.task1 = Task.objects.create(title='Laundry', description='Do laundry')

    with pytest.raises(ValueError, match="Field 'id' expected a number but got 'SomeInvlaidID'"):
      Task.objects.filter(id="SomeInvlaidID").delete()   