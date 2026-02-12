import factory
from tasks.models import Task

class TaskFactory(factory.django.DjangoModelFactory):
  class Meta:
    model = Task

  title = factory.Faker("sentence", nb_words=3)
  description = factory.Faker("sentence", nb_words=3)