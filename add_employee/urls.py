from django.urls import path
from . import views

urlpatterns = [
    path('add_employee/', views.add_employee, name='add_employee'),
    # path('department/', views.department, name='department'),
    # path('employee_shifts/', views.employee_shifts, name='employee_shifts'),
    path('department/', views.department, name='department'),
    # path('employee_overall_list/', views.employee_overall_list, name='employee_overall_list'),
    path('get-departments/', views.get_departments, name='get_departments'),
    path('get_designations/', views.get_designations, name='get_designations'),
    path('designation/', views.designation, name='designation'),
    path('shifts/', views.shifts, name='shifts'),
    path('get-shift/', views.get_shifts, name='get_shifts'),
    path('get-shifts/', views.shifts_operations, name='shift_operations'),
    # path('employee/list/', views.employee_list, name='employee_list'),
    # path('employee/view/<int:employee_id>/',views. view_employee, name='view_employee'),
    # path('employee/edit/<int:employee_id>/', views.edit_employee, name='edit_employee'),
    # path('employee/delete/<int:employee_id>/', views.delete_employee, name='delete_employee'),
    path('employees/', views.employee_overall_list, name='employee_overall_list'),
    path('employee/<int:employee_id>/details/', views.employee_details, name='employee_details'),
    path('employee/<int:employee_id>/update/', views.update_employee, name='update_employee'),
    path('employee/<int:employee_id>/delete/', views.delete_employee, name='delete_employee'),
]
