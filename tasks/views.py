from django.shortcuts import render
from django.http import HttpResponse
from tasks.forms import TaskModelForm
from tasks.models import Employee,Task
from datetime import *

# Create your views here.
def manager_dashboard(request):
    return render(request,"dashboard/admin-dashboard.html")

def user_dashboard(request):
    return render(request,"dashboard/user-dashboard.html")

def form_veiw(request):
    
    form=TaskModelForm()

    if request.method=="POST":
        form=TaskModelForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request,"dashboard/create-form.html",{"msg":"Form Submitted"})
            # Django Form
            # data=form.cleaned_data
            # title=data.get('description')
            # description=data.get('description')
            # due_date=data.get('due_date')
            # assigned_to=data.get('assigned_to')

            # task=Task.objects.create(title=title,description=description,due_date=due_date)
            # for emp_id in assigned_to:
            #     employee=Employee.objects.get(id=emp_id)
            #     task.assigned_to.add(employee) 
            return HttpResponse("Form Submitted Successfully")    

    context={"frm":form}
    return render(request,"dashboard/create-form.html",context)