from django.test import Client
from tasks.models import Task
from django.test import LiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class TaskCreateTest(LiveServerTestCase):
  def setUp(self):
    task1 = Task.objects.create(title='Laundry', description='Do laundry')

    self.browser = webdriver.Chrome()
    self.browser.implicitly_wait(10)

  def tearDown(self):
    self.browser.quit()

  def test_can_create_new_task(self):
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

    WebDriverWait(self.browser, 10).until(
      EC.presence_of_element_located((By.ID, "Dishes"))
    )
    
    tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

    self.assertIn('Title: Laundry\nDescription: Do laundry\nCompleted: False', tasks_text)
    self.assertIn('Title: Dishes\nDescription: Do dishes\nCompleted: False', tasks_text)

  def test_task_title_cant_be_empty(self):
    self.browser.get(self.live_server_url + '')

    title_input = self.browser.find_element(By.NAME, 'title')
    description_input = self.browser.find_element(By.NAME, 'description')
    submit_button = self.browser.find_element(By.ID, "createtask")

    description_input.send_keys('Do dishes')
    submit_button.click()

    WebDriverWait(self.browser, 10).until(
      EC.presence_of_element_located((By.ID, "errors"))
    )

    errors_div = self.browser.find_element(By.ID, "errors")

    self.assertIn("title: This field cannot be blank", errors_div.text)


  def test_task_description_cant_be_empty(self):
    self.browser.get(self.live_server_url + '')

    title_input = self.browser.find_element(By.NAME, 'title')
    description_input = self.browser.find_element(By.NAME, 'description')
    submit_button = self.browser.find_element(By.ID, "createtask")

    title_input.send_keys('Dishes')
    submit_button.click()

    WebDriverWait(self.browser, 10).until(
      EC.presence_of_element_located((By.ID, "errors"))
    )

    errors_div = self.browser.find_element(By.ID, "errors")

    self.assertIn("description: This field cannot be blank", errors_div.text)
    
  def test_task_title_cant_contain_special_chars(self):
    self.browser.get(self.live_server_url + '')

    title_input = self.browser.find_element(By.NAME, 'title')
    description_input = self.browser.find_element(By.NAME, 'description')
    submit_button = self.browser.find_element(By.ID, "createtask")

    title_input.send_keys('@#$!')
    description_input.send_keys('some description')
    submit_button.click()

    WebDriverWait(self.browser, 10).until(
      EC.presence_of_element_located((By.ID, "errors"))
    )

    errors_div = self.browser.find_element(By.ID, "errors")

    self.assertIn("title: Title can't contain special characters", errors_div.text)


  def test_task_description_cant_contain_special_chars(self):
    self.browser.get(self.live_server_url + '')

    title_input = self.browser.find_element(By.NAME, 'title')
    description_input = self.browser.find_element(By.NAME, 'description')
    submit_button = self.browser.find_element(By.ID, "createtask")

    title_input.send_keys('some title')
    description_input.send_keys('@#$!')
    submit_button.click()

    WebDriverWait(self.browser, 10).until(
      EC.presence_of_element_located((By.ID, "errors"))
    )

    errors_div = self.browser.find_element(By.ID, "errors")

    self.assertIn("description: Description can't contain special characters", errors_div.text)
      
