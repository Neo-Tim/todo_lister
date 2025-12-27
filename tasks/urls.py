from django.urls import path
from . import views

urlpatterns=[
    path('', views.home, name='home'),
    path('tasks/create/', views.create_task, name='create_task'),
    path('tasks/<int:pk>/delete/', views.delete_task, name='delete_task'),
]
