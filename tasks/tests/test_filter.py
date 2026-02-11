from django.test import Client
from tasks.models import Task
from django.test import LiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TaskFilterTest(LiveServerTestCase):
  def setUp(self):
    self.task1 = Task.objects.create(title='Laundry', description='Do laundry')
    self.task2 = Task.objects.create(title='Clean', description='Clean up', completed=True)
    self.task3 = Task.objects.create(title='Dog', description='Walk dog', completed=True)


    self.browser = webdriver.Chrome()
    self.browser.implicitly_wait(10)

  def tearDown(self):
    self.browser.quit()

  def test_can_filter_tasks_by_title(self):
    self.browser.get(self.live_server_url + '')

    task1 = self.browser.find_element(By.ID, f"task{self.task1.id}")
    task2 = self.browser.find_element(By.ID, f"task{self.task2.id}")
    task3 = self.browser.find_element(By.ID, f"task{self.task3.id}")
    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertIn('Title: Laundry\nDescription: Do laundry\nCompleted: False', tasks_text)
    self.assertIn('Title: Clean\nDescription: Clean up\nCompleted: True', tasks_text)
    self.assertIn('Title: Dog\nDescription: Walk dog\nCompleted: True', tasks_text)

    filter_search_bar = self.browser.find_element(By.ID, f"filtersearchbar")
    filter_search_button = self.browser.find_element(By.ID, f"filtersearchbutton")

    filter_search_bar.send_keys('Laun')
    filter_search_button.click()

    WebDriverWait(self.browser, 10).until_not(
      EC.text_to_be_present_in_element((By.ID, f"task{self.task3.id}"), 'Title: Dog')
    )

    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertIn('Title: Laundry\nDescription: Do laundry\nCompleted: False', tasks_text)
    self.assertNotIn('Title: Dog\nDescription: Walk dog\nCompleted: True', tasks_text)
    self.assertNotIn('Title: Clean\nDescription: Clean up\nCompleted: True', tasks_text)


  def test_can_filter_tasks_by_multiple_titles(self):
    self.browser.get(self.live_server_url + '')

    task1 = self.browser.find_element(By.ID, f"task{self.task1.id}")
    task2 = self.browser.find_element(By.ID, f"task{self.task2.id}")
    task3 = self.browser.find_element(By.ID, f"task{self.task3.id}")
    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertIn('Title: Laundry\nDescription: Do laundry\nCompleted: False', tasks_text)
    self.assertIn('Title: Clean\nDescription: Clean up\nCompleted: True', tasks_text)
    self.assertIn('Title: Dog\nDescription: Walk dog\nCompleted: True', tasks_text)

    filter_search_bar = self.browser.find_element(By.ID, f"filtersearchbar")
    filter_search_button = self.browser.find_element(By.ID, f"filtersearchbutton")

    filter_search_bar.send_keys('Laundry Clean')
    filter_search_button.click()

    WebDriverWait(self.browser, 10).until_not(
      EC.text_to_be_present_in_element((By.ID, f"task{self.task3.id}"), 'Title: Dog')
    )

    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertIn('Title: Laundry\nDescription: Do laundry\nCompleted: False', tasks_text)
    self.assertIn('Title: Clean\nDescription: Clean up\nCompleted: True', tasks_text)
    self.assertNotIn('Title: Dog\nDescription: Walk dog\nCompleted: True', tasks_text)



