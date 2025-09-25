from django.urls import path
from . import views  # Import views from the current app

urlpatterns = [
    # Ensure there is a trailing slash in the URL pattern
    # path('employee_overall_list/', views.employee_overall_list, name='employee_overall_list'),
    # path('employee/list/', views.employee_overall_list, name='employee_overall_list'),
    # path('employee/<int:employee_id>/details/', views.get_employee_details, name='get_employee_details'),
    # path('employee/<int:employee_id>/update/', views.update_employee_section, name='update_employee_section'),
    # path('employee/<int:employee_id>/delete/', views.delete_employee, name='delete_employee'),
]
