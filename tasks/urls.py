from django.urls import path
from .views import RegisterView
from .views import TaskListCreateView, TaskDetailView, login_ui, tasks_ui

urlpatterns = [
    path('register/', RegisterView.as_view()),

    path('tasks/', TaskListCreateView.as_view()),
    path('tasks/<int:pk>/', TaskDetailView.as_view()),
    path("login-ui/", login_ui),
    path("tasks-ui/", tasks_ui),
]
