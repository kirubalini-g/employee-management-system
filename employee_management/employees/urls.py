from django.urls import path
from . import views

urlpatterns = [
    path('', views.add_employee, name='add_employee'),
    path('employees/',views.employee_list,name='employee_list'),
    path('update/<int:id>/', views.update_employee, name='update_employee'),
    path('delete/<int:id>/', views.delete_employee, name='delete_employee'),
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
]
