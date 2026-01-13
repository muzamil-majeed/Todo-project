from django.urls import path
from . import views



urlpatterns = [
    path("",views.TaskView.as_view(),name="tasks"),
    path("toggle/<int:id>/",views.toggle_task,name = "toggle_task"),
    path("delete/<int:id>",views.delete_task,name="delete_task"),
]
