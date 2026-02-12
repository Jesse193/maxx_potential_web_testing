from django.test import Client
from tasks.models import Task
from django.test import LiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from tasks.tests.factory import TaskFactory

class TaskFunctionalityTest(LiveServerTestCase):
  def setUp(self):
    tasks = TaskFactory.create_batch(100)
    self.task1 = Task.objects.create(title='Laundry', description='Do laundry')

    self.browser = webdriver.Chrome()
    self.browser.implicitly_wait(10)

  def tearDown(self):
    self.browser.quit()

  def test_functionality(self):
    self.browser.get(self.live_server_url + '')

    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertIn('Title: Laundry\nDescription: Do laundry\nCompleted: False', tasks_text)
    self.assertNotIn('Title: Dishes\nDescription: Do dishes\nCompleted: False', tasks_text)

    title_input = self.browser.find_element(By.NAME, 'title')
    description_input = self.browser.find_element(By.NAME, 'description')
    submit_button = self.browser.find_element(By.ID, "createtask")

    title_input.send_keys('Dishes')
    description_input.send_keys('Do dishes')
    submit_button.click()

    WebDriverWait(self.browser, 20).until(
      EC.presence_of_element_located((By.ID, "Dishes"))
    )
    
    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertIn('Title: Laundry\nDescription: Do laundry\nCompleted: False', tasks_text)
    self.assertIn('Title: Dishes\nDescription: Do dishes\nCompleted: False', tasks_text)

    patch_button = self.browser.find_element(By.ID, f"markcomplete{self.task1.id}")

    patch_button.click()

    WebDriverWait(self.browser, 10).until(
      EC.text_to_be_present_in_element((By.ID, "Laundry"), "Completed: True")
    )

    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertIn('Title: Laundry\nDescription: Do laundry\nCompleted: True', tasks_text)
    self.assertIn('Title: Dishes\nDescription: Do dishes\nCompleted: False', tasks_text)

    delete_button = self.browser.find_element(By.ID, f"delete{self.task1.id}")

    delete_button.click()

    WebDriverWait(self.browser, 20).until_not(
      EC.presence_of_element_located((By.ID, "Laundry"))
    )

    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertNotIn('Title: Laundry\nDescription: Do laundry\nCompleted: True', tasks_text)
    self.assertIn('Title: Dishes\nDescription: Do dishes\nCompleted: False', tasks_text)

    