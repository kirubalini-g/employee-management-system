from django.shortcuts import render, redirect
from .forms import EmployeeForm
from .models import Employee
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required


def add_employee(request):

    form = EmployeeForm()

    if request.method == 'POST':
        form = EmployeeForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('/employees')

    return render(request, 'add_employee.html', {'form': form})

@login_required
def employee_list(request):

    # employees = Employee.objects.all()

    # return render(request, 'employee_list.html', {'employees': employees})
    query = request.GET.get('search')

    if query:
        employees = Employee.objects.filter(name__icontains=query)
    else:
        employees = Employee.objects.all()

    return render(request, 'employee_list.html', {'employees': employees})

@login_required
def update_employee(request, id):

    employee = Employee.objects.get(id=id)

    form = EmployeeForm(instance=employee)

    if request.method == 'POST':

        form = EmployeeForm(request.POST, instance=employee)

        if form.is_valid():
            form.save()
            return redirect('/employees')

    return render(request, 'update_employee.html', {'form': form})


@login_required
def delete_employee(request, id):

    employee = Employee.objects.get(id=id)

    employee.delete()

    return redirect('/employees')



def user_login(request):

    if request.method == 'POST':

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:

            login(request, user)

            return redirect('/employees')

    return render(request, 'login.html')

def user_logout(request):
    logout(request)

    return redirect('/')
