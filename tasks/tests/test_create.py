from django.test import Client
from tasks.models import Task
from django.test import LiveServerTestCase
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

class TaskCreateTest(LiveServerTestCase):
  def setUp(self):
    task1 = Task.objects.create(title='Laundry', description='Do laundry')

    self.browser = webdriver.Chrome()
    self.browser.implicitly_wait(10)

  def tearDown(self):
    self.browser.quit()

  def test_can_create_new_task(self):
    self.browser.get(self.live_server_url + '')

    self.assertIn('Tasks:', self.browser.page_source)
    self.assertIn('Title: Laundry', self.browser.page_source)

    assert "Dishes" not in self.browser.page_source

    title_input = self.browser.find_element(By.NAME, 'title')
    description_input = self.browser.find_element(By.NAME, 'description')
    submit_button = self.browser.find_element(By.CSS_SELECTOR, "[type='submit']")

    title_input.send_keys('Dishes')
    description_input.send_keys('Do dishes')
    submit_button.click()

    self.assertIn('Title: Dishes', self.browser.page_source)

  def test_task_title_cant_be_empty(self):
    self.browser.get(self.live_server_url + '')

    title_input = self.browser.find_element(By.NAME, 'title')
    description_input = self.browser.find_element(By.NAME, 'description')
    submit_button = self.browser.find_element(By.CSS_SELECTOR, "[type='submit']")

    description_input.send_keys('Do dishes')
    submit_button.click()

    self.assertIn("title: This field cannot be blank", self.browser.page_source)


  def test_task_description_cant_be_empty(self):
    self.browser.get(self.live_server_url + '')

    title_input = self.browser.find_element(By.NAME, 'title')
    description_input = self.browser.find_element(By.NAME, 'description')
    submit_button = self.browser.find_element(By.CSS_SELECTOR, "[type='submit']")

    title_input.send_keys('Dishes')
    submit_button.click()

    self.assertIn("description: This field cannot be blank", self.browser.page_source)
    

      
