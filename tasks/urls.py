from django.urls import path
from . import views

urlpatterns = [
  path('', views.tasks, name='tasks'),
  path('delete/<str:id>', views.delete, name='delete'),
  path('patch/<int:id>', views.patch, name='patch'),
  path('search/', views.filter, name="filter")
]