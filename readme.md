<h1>To Get DB started</h1>
In the console: <br>
run <br>

```
python3 manage.py makemigrations 
```
&
<br>

```
python3 manage.py migrate
```

<h1>To run app</h1>
In the console: <br>
run <br>

```
python3 manage.py runserver
```

<h1>To run Tests with test coverage</h1>
In the console: <br>
run <br>

```
coverage run --source=tasks manage.py test tasks.tests
```
<br>
For test coverage report: <br>

```
coverage report -m
```

<h1>Test Documentation:</h1>
<h2>Model Tests (test_models.py)</h2>
<p>My overall thoughts was to test that an object of the Task model could be created successfully</p>

1. Title Tests:
my thoughts were to test that the title of a Task object were what was expected and that the title can't be too long, blank, or contain special characters. I did these test to see if there were validation errors thrown as expected.

2. Description:
my thoughts were to test that the description of a Task object was what was expected and that the description can't be too long, blank, or contain special characters. I did these test to see if there were validation errors thrown as expected.

3. Completion Status:
I wanted to test that a newly created Task object has a default value of <strong>False</strong> for the <strong>Completed</strong> collumn. If a task is being added to a todo list it most likely isn't already done. I also tested that the completion status can successfully be updated.

<h1>CRUD Tests</h1>
<p>My thought process for the CRUD tests was to use selenium webdriver to visit the tasks page and test the CRUD functionality. I decided to keep the app to one page so that users wouldn't have to click a link to go to a seperate page to add a new task, edit completion status of a task, delete a task, or search for specific task(s). This way they can see if they already have a task added, its status, and dont have to keep going back to the index page to check on the task list.</p>

<h2>Create Tests (test_create.py)</h2>
<p>My strategy for Create function testing was to visit the tasks page and test that submitting a form successfully creates a task and the new task is visible on the tasks page without having to refresh. For edge testing I tested that an error message displays when the title and/or the description field is empty, too long, or contains special characters.</p>

<h2>Update Tests (test_patch.py)</h2>
<p>My strategy for the Patch/Update function was to visit the tasks page and test that the update completion status button changes the completed status to True if it was False and vice versa. I did these tests to make sure that the patch/update doesn't only work to set a completion status to True or to False. I also tested that after updating a task completion that the other tasks completion status isn't affected. I did this test because a successful patch/update should only affect one specific task by its primary key.

<h2>Delete Tests (test_destroy.py)</h2>
<p>My strategy for the Destroy/Delete function was to visit the tasks page and test that the Delete task button successfully deletes the task and that it is no longer present on the tasks page. I also tested that the other tasks that were not intended to be deleted were still present. The reason why I tested that the other tasks were still present is that the successful deletion should reload the Task model data. Also, a successful deletion should only affect one specific task by its primary key.</p>

<h1>Other Tests</h1>
<h2>Filter Tasks (test_filter.py)</h2>
<p>For testing the filter functionality I first tested that with three created tasks that searching part of a title shows one matching task and the other two tasks not being present. I did this test bacuase the filter should only return tasks matching by title. Second, I tested that multiple matching tasks appear by searching for two titles with the third not being present. I did this to test that multiple tasks that match by title can be returned</p>

<h2>Test User Workflow (test_functionality.py)</h2>
<p>My strategy for this was to test the expected functionality of the app from creating a task, to updating the completin status, and then to deleting the task. I also used Factory boy to automatically generate 100 tasks in order to test the app with a large dataset. I tested with a large dataset to see if there was any unexpected behavior of the app.</p>

<h2>Bugs Experinced in Testing</h2>
<p>A bug I experienced wass that sometimes running tests where I expected text to be present on the page or vice versa would pass but sometimes fail. After searching on the internet I found that with Selenium using the following below to test that text was present in the page can be unrelaible.

```
  self.assertIn('Dog', driver.page_source)
```
The problem was that this looks at the entire html body and sometimes too quickly before a task has a chance to appear after being created, completion status updated, or be removed after deleted. So I changed my tests to use the following below to wait for an element to appear and to define the element to explicity look at rather than the entire page's html.

Example of looking for task with the title 'Dog' to be present on the page:
```
WebDriverWait(self.browser, 5).until(
  EC.text_to_be_present_in_element((By.ID, "Dog"), 'Title: Dog')
)
tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

self.assertIn('Dog', tasks_text)
```

Example of looking for task with updated completion status of 'False':
```
WebDriverWait(self.browser, 10).until(
  EC.text_to_be_present_in_element((By.ID, "Clean"), "Completed: False")
)

tasks_text = self.browser.find_element(By.TAG_NAME, 'ul').text

self.assertIn('Title: Clean\nDescription: Clean up\nCompleted: False', tasks_text)
```

</p>

<br>

<p> Another bug that I experinced was that I originally set the


```<li>``` element for each Task object to be like ```<li id="task-{{task.id}}">``` 
```
{% for task in tasks %}
  <li id="task-{{task.id}}">Title: {{task.title}} <br>Description: {{task.description}} <br>Completed: {{task.completed}}</li>
{% endfor %}
```
This would be ideal in that it would allow Selenium to find a unique element by the Task object's primary key (id) without risk of there being duplicate ```<li>``` element ids: 

<strong>Selenium test example of expecting the text "Completed: False" inside of the specific ```<li>``` element:</strong>

```
EC.text_to_be_present_in_element((By.ID, f"task-{task1.id}"), "Completed: False")
```

This initially worked well with the model tests where I had access to the Task object's primary key (id). But, as soon as I started testing the Create function form, I had difficulty with Selenium being able to find the specific ```<li>``` element. This is because I didn't have access to the newly create Task object primary key (id). To circumvent this I changed the ```<li>``` element for each Task object to be like ```<li id="{{task.title}}">``` 

```
{% for task in tasks %}
  <li id="{{task.title}}">Title: {{task.title}} <br>Description: {{task.description}} <br>Completed: {{task.completed}}</li>
{% endfor %}
```
However, this does have the risk of there being duplicate ```<li id=>``` if there are two or more task created with the same exact title.