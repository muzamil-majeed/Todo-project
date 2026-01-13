from django.shortcuts import render,redirect
from django.views import View
from .models import Task
from .forms import TaskForm
from django.contrib.auth.mixins import LoginRequiredMixin

# Create your views here.


class TaskView( LoginRequiredMixin,View):
    
    def get(self, request):
        tasks = Task.objects.filter(user =  request.user)
        form = TaskForm()
        context = {
            "tasks":tasks,
            "form":form
        }
        return render(request,"todo_app/task_list.html",context)

    def post(self,request):
        tasks = Task.objects.filter(user =  request.user)
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.user = request.user
            task.save()
            return redirect("tasks")
        
        context = {
            "form":form,
            "tasks":tasks
        }
        return render(request,"todo_app/task_list.html",context)


def toggle_task(requset,id):
    task = Task.objects.get(id = id ,user = requset.user)  
    task.completed = not task.completed
    task.save()
    return redirect("tasks")


def delete_task(request,id):
    task = Task.objects.get(id = id ,user = request.user)
    task.delete()
    return redirect("tasks")
    