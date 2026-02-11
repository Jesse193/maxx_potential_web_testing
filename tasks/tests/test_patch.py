from django.test import Client
from tasks.models import Task
from django.test import LiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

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

    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertIn('Title: Laundry\nDescription: Do laundry\nCompleted: False', tasks_text)
    self.assertIn('Title: Clean\nDescription: Clean up\nCompleted: True', tasks_text)


    patch_button = self.browser.find_element(By.ID, f"markcomplete{self.task1.id}")

    patch_button.click()

    WebDriverWait(self.browser, 10).until(
      EC.text_to_be_present_in_element((By.ID, "Laundry"), "Completed: True")
    )

    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertIn('Title: Laundry\nDescription: Do laundry\nCompleted: True', tasks_text)
    
    
  def test_can_mark_task_incomplete(self):
    self.browser.get(self.live_server_url + '')

    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertIn('Title: Laundry\nDescription: Do laundry\nCompleted: False', tasks_text)
    self.assertIn('Title: Clean\nDescription: Clean up\nCompleted: True', tasks_text)

    patch_button = self.browser.find_element(By.ID, f"markincomplete{self.task2.id}")

    patch_button.click()

    WebDriverWait(self.browser, 10).until(
      EC.text_to_be_present_in_element((By.ID, "Clean"), "Completed: False")
    )

    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertIn('Title: Clean\nDescription: Clean up\nCompleted: False', tasks_text)

