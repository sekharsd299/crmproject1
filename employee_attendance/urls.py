


from django.urls import path
from employee_attendance import views


urlpatterns = [
    path('employee_attendances/',views.employee_attendances, name='employee_attendances'),  
]