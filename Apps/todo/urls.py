from django.urls import path
from .views import (
    CreateTaskView,
    TaskListView,
    UpdateTaskView,
    DeleteTaskView,
    ExportTaskView,
    UploadTasksView
)

urlpatterns = [
    path('create_task/', CreateTaskView.as_view()),
    path('task_list/', TaskListView.as_view()),
    path('update_task/<int:pk>/', UpdateTaskView.as_view()),
    path('delete_task/<int:pk>/', DeleteTaskView.as_view()),
    path('export_task/', ExportTaskView.as_view()),
    path('upload_tasks/', UploadTasksView.as_view()),
]
