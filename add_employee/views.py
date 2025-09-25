
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.db import transaction
from loginapp.models import Token  # Import the Token model
import json
from .forms import (EmployeeInfoForm, EmployeeOfficialInfoForm, PersonalInfoForm, 
                    DatesForm, PayrollForm, LeaveForm)
from .models import Employee,Leave

def add_employee(request):
    # Token Authentication
    auth_token = request.session.get('auth_token')
    
    if not auth_token:
        return JsonResponse({'error': 'No authentication token provided'}, status=401)
    
    try:
        token = Token.objects.get(token=auth_token)
        if token.is_expired():
            return JsonResponse({'error': 'Token has expired'}, status=401)
    except Token.DoesNotExist:
        return JsonResponse({'error': 'Invalid token'}, status=401)
    departments = Department.objects.all()
    shifts= Shift.objects.all()
    if request.method == 'POST':
        try:
            with transaction.atomic():
                # Create Employee instance
                employee = Employee.objects.create(
                    first_name=request.POST.get('first_name'),
                    last_name=request.POST.get('last_name'),
                    email=request.POST.get('email'),
                    password=request.POST.get('password'),  # Note: Should hash password in production
                    designation=request.POST.get('designation'),
                    employee_code=request.POST.get('employee_code'),
                    job_title=request.POST.get('job_title'),
                    employee_type=request.POST.get('employee_type'),
                    department=request.POST.get('department'),
                    location=request.POST.get('location'),
                    assigned_shift=request.POST.get('assigned_shift'),
                    notification_to_own=request.POST.get('notification_to_own') == 'true',
                    notification_to_manager=request.POST.get('notification_to_manager') == 'true',
                    notification_to_admin=request.POST.get('notification_to_admin') == 'true',
                    address1=request.POST.get('address1'),
                    address2=request.POST.get('address2'),
                    country=request.POST.get('country'),
                    state=request.POST.get('state'),
                    city=request.POST.get('city'),
                    zip_code=request.POST.get('zip_code'),
                    mobile_number=request.POST.get('mobile_number'),
                    emergency_contact=request.POST.get('emergency_contact'),
                    gender=request.POST.get('gender'),
                    join_date=request.POST.get('join_date') or None,
                    termination_date=request.POST.get('termination_date') or None,
                    date_of_birth=request.POST.get('date_of_birth') or None,
                    employee_language=request.POST.get('employee_language'),
                    basic_salary=request.POST.get('basic_salary') or 0,
                    hra=request.POST.get('hra') or 0,
                    conveyance_allowance=request.POST.get('conveyance_allowance') or 0,
                    medical_allowance=request.POST.get('medical_allowance') or 0,
                    other_allowance=request.POST.get('other_allowance') or 0,
                    bonus=request.POST.get('bonus') or 0,
                    uan_number=request.POST.get('uan_number'),
                    bank_name=request.POST.get('bank_name'),
                    account_number=request.POST.get('account_number'),
                    esi_number=request.POST.get('esi_number'),
                )

                # Handle signature file
                if 'electronic_signature' in request.FILES:
                    employee.electronic_signature = request.FILES['electronic_signature']
                    employee.save()

                # Handle leaves
                leaves_data = json.loads(request.POST.get('leaves', '[]'))
                for leave_data in leaves_data:
                    Leave.objects.create(
                        employee=employee,
                        leave_name=leave_data['leave_name'],
                        short_code=leave_data['short_code'],
                        number_of_leaves=int(leave_data['number_of_leaves'])
                    )

                return JsonResponse({'success': True, 'message': 'Employee added successfully'})

        except Exception as e:
            return JsonResponse({'success': False, 'error': str(e)}, status=400)

    # GET request - initialize empty forms
    context = {
        'emp_info_form': EmployeeInfoForm(),
        'emp_official_form': EmployeeOfficialInfoForm(),
        'personal_info_form': PersonalInfoForm(),
        'dates_form': DatesForm(),
        'departments':departments,
        'payroll_form': PayrollForm(),
        'leave_form': LeaveForm(),
        'token': auth_token,
        'shifts':shifts,
    }
    return render(request, 'addemployee.html', context)














from django.shortcuts import render
from loginapp.models import CustomUser, Token
from django.http import JsonResponse
from .models import Department
import json

def department(request):
    auth_token = request.session.get('auth_token', None)
    if not auth_token:
        return JsonResponse({'error': 'No authentication token provided'}, status=401)
    
    try:
        token = Token.objects.get(token=auth_token)
        if token.is_expired():
            return JsonResponse({'error': 'Token has expired'}, status=401)
    except Token.DoesNotExist:
        return JsonResponse({'error': 'Invalid token'}, status=401)

    if request.method == 'POST':
        data = json.loads(request.body)
        action = data.get('action')
        
        if action == 'add':
            department_name = data.get('name')
            department_id = data.get('id')
            
            if Department.objects.filter(department_id=department_id).exists():
                return JsonResponse({'error': 'Department ID already exists'}, status=400)
                
            department = Department.objects.create(
                department_id=department_id,
                name=department_name
            )
            return JsonResponse({
                'success': True,
                'department': {
                    'id': department.department_id,
                    'name': department.name
                }
            })
            
        elif action == 'edit':
            department_id = data.get('id')
            new_name = data.get('name')
            
            try:
                department = Department.objects.get(department_id=department_id)
                department.name = new_name
                department.save()
                return JsonResponse({'success': True})
            except Department.DoesNotExist:
                return JsonResponse({'error': 'Department not found'}, status=404)
                
        elif action == 'delete':
            department_id = data.get('id')
            
            try:
                department = Department.objects.get(department_id=department_id)
                department.delete()
                return JsonResponse({'success': True})
            except Department.DoesNotExist:
                return JsonResponse({'error': 'Department not found'}, status=404)
    
    elif request.method == 'GET':
        departments = Department.objects.all()
        department_list = [{'id': dept.department_id, 'name': dept.name} 
                         for dept in departments]
        
        context = {
            'token': auth_token,
            'departments': department_list
        }
        return render(request, "department.html", context)

# Get departments for add employee form
def get_departments(request):
    if request.method == 'GET':
        departments = Department.objects.all()
        department_list = [{'id': dept.department_id, 'name': department.name} 
                         for dept in departments]
        return JsonResponse({'departments': department_list})









from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.core.exceptions import ObjectDoesNotExist
import json
from datetime import datetime
from .models import Shift
@csrf_exempt
def shifts(request):
    # Authentication check
    auth_token = request.session.get('auth_token', None)
    if not auth_token:
        return JsonResponse({'error': 'No authentication token provided'}, status=401)
    
    try:
        token = Token.objects.get(token=auth_token)
        if token.is_expired():
            return JsonResponse({'error': 'Token has expired'}, status=401)
    except Token.DoesNotExist:
        return JsonResponse({'error': 'Invalid token'}, status=401)

    if request.method == 'POST':
        try:
            if request.content_type != 'application/json':
                return JsonResponse({'error': 'Content-Type must be application/json'}, status=400)
            
            data = json.loads(request.body)
            action = data.get('action')

            if action == 'add':
                # Validate required fields
                required_fields = ['code', 'name', 'in_time', 'out_time', 'hours']
                if not all(field in data for field in required_fields):
                    return JsonResponse({'error': 'Missing required fields'}, status=400)

                # Check for duplicate shift code
                if Shift.objects.filter(code=data['code']).exists():
                    return JsonResponse({'error': 'Shift code already exists'}, status=400)

                # Create new shift
                shift = Shift.objects.create(
                    code=data['code'],
                    name=data['name'],
                    in_time=data['in_time'],
                    out_time=data['out_time'],
                    hours=data['hours']
                )

                return JsonResponse({
                    'success': True,
                    'shift': {
                        'id': shift.id,
                        'code': shift.code,
                        'name': shift.name,
                        'in_time': shift.in_time,
                        'out_time': shift.out_time,
                        'hours': shift.hours
                    }
                })

        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    elif request.method == 'GET':
        try:
            shifts = Shift.objects.all()
            shifts_list = [{
                'id': shift.id,
                'code': shift.code,
                'name': shift.name,
                'in_time': shift.in_time,
                'out_time': shift.out_time,
                'hours': shift.hours
            } for shift in shifts]

            if request.headers.get('X-Requested-With') == 'XMLHttpRequest':
                return JsonResponse({'shifts': shifts_list})
            else:
                context = {
                    'token': auth_token,
                    'shifts': shifts_list
                }
                return render(request, "employee_shifts.html", context)

        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Method not allowed'}, status=405)

# @csrf_exempt
# def shift_operations(request):
#     auth_token = request.session.get('auth_token', None)
#     if not auth_token:
#         return JsonResponse({'error': 'No authentication token provided'}, status=401)

#     try:
#         if request.method in ['PUT', 'DELETE']:
#             data = json.loads(request.body)
#             shift_id = data.get('id')
            
#             try:
#                 shift = Shift.objects.get(id=shift_id)  # Changed from shift_id to id
#             except Shift.DoesNotExist:
#                 return JsonResponse({'error': 'Shift not found'}, status=404)

#             if request.method == 'PUT':
#                 shift.code = data.get('code', shift.code)
#                 shift.name = data.get('name', shift.name)
#                 shift.in_time = data.get('in_time', shift.in_time)
#                 shift.out_time = data.get('out_time', shift.out_time)
#                 shift.hours = data.get('hours', shift.hours)
#                 shift.save()
                
#                 return JsonResponse({
#                     'success': True,
#                     'shift': {
#                         'id': shift.id,
#                         'code': shift.code,
#                         'name': shift.name,
#                         'in_time': shift.in_time,
#                         'out_time': shift.out_time,
#                         'hours': shift.hours
#                     }
#                 })

#             elif request.method == 'DELETE':
#                 shift.delete()
#                 return JsonResponse({'success': True})

#     except json.JSONDecodeError:
#         return JsonResponse({'error': 'Invalid JSON format'}, status=400)
#     except Exception as e:
#         return JsonResponse({'error': str(e)}, status=500)

#     return JsonResponse({'error': 'Method not allowed'}, status=405)


@csrf_exempt
def shifts_operations(request):
    if request.method == 'PUT':
        try:
            data = json.loads(request.body.decode('utf-8'))
            shift_id = data.get('id')

            if not shift_id:
                return JsonResponse({'error': 'Shift ID is required'}, status=400)

            shift = Shift.objects.get(id=shift_id)  # Fix here

            shift.name = data.get('name', shift.name)
            shift.in_time = data.get('in_time', shift.in_time)
            shift.out_time = data.get('out_time', shift.out_time)
            shift.hours = data.get('hours', shift.hours)
            shift.save()

            return JsonResponse({'success': True, 'message': 'Shift updated successfully'})

        except Shift.DoesNotExist:
            return JsonResponse({'error': 'Shift not found'}, status=404)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    elif request.method == 'DELETE':
        try:
            data = json.loads(request.body.decode('utf-8'))
            shift_id = data.get('id')

            if not shift_id:
                return JsonResponse({'error': 'Shift ID is required'}, status=400)

            shift = Shift.objects.get(id=shift_id)  # Fix here
            shift.delete()

            return JsonResponse({'success': True, 'message': 'Shift deleted successfully'})

        except Shift.DoesNotExist:
            return JsonResponse({'error': 'Shift not found'}, status=404)
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON format'}, status=400)
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)

    return JsonResponse({'error': 'Invalid request method'}, status=405)


def get_shifts(request):
    if request.method == 'GET':
        shifts = Shift.objects.all()
        shifts_list = [{'id': shift.id,'code':shift.code, 'name': shift.name,'in_time': shift.in_time,
                'out_time': shift.out_time,
                'hours': shift.hours} 
                         for shift in shifts]
        return JsonResponse({'shifts': shifts_list})






# def designation(request):

#     auth_token = request.session.get('auth_token', None)
#     if auth_token:
#         try:
#             token = Token.objects.get(token=auth_token)
#             if token.is_expired():
#                 return JsonResponse({'error': 'Token has expired'}, status=401)
#         except Token.DoesNotExist:
#             return JsonResponse({'error': 'Invalid token'}, status=401)
#     # Pass token to the template if needed
#     context = {
#         'token': auth_token,
#     }

#     return render(request, "designation.html",context)









# from django.shortcuts import render
# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# from loginapp.models import Token
# from .models import Designation
# import json

# @csrf_exempt  # Remove this if using CSRF tokens in requests
# def designation(request):
#     auth_token = request.session.get('auth_token', None)
#     if not auth_token:
#         return JsonResponse({'error': 'No authentication token provided'}, status=401)
    
#     try:
#         token = Token.objects.get(token=auth_token)
#         if token.is_expired():
#             return JsonResponse({'error': 'Token has expired'}, status=401)
#     except Token.DoesNotExist:
#         return JsonResponse({'error': 'Invalid token'}, status=401)

#     if request.method == 'POST':
#         try:
#             data = json.loads(request.body)
#             action = data.get('action')

#             if action == 'add':
#                 designation_id = data.get('id')
#                 designation_name = data.get('name')

#                 if Designation.objects.filter(designation_id=designation_id).exists():
#                     return JsonResponse({'error': 'Designation ID already exists'}, status=400)

#                 designation = Designation.objects.create(
#                     designation_id=designation_id,
#                     name=designation_name
#                 )
#                 return JsonResponse({'success': True})

#             elif action == 'edit':
#                 designation_id = data.get('id')
#                 new_name = data.get('name')

#                 try:
#                     designation = Designation.objects.get(designation_id=designation_id)
#                     designation.name = new_name
#                     designation.save()
#                     return JsonResponse({'success': True})
#                 except Designation.DoesNotExist:
#                     return JsonResponse({'error': 'Designation not found'}, status=404)

#             elif action == 'delete':
#                 designation_id = data.get('id')

#                 try:
#                     designation = Designation.objects.get(designation_id=designation_id)
#                     designation.delete()
#                     return JsonResponse({'success': True})
#                 except Designation.DoesNotExist:
#                     return JsonResponse({'error': 'Designation not found'}, status=404)

#         except json.JSONDecodeError:
#             return JsonResponse({'error': 'Invalid JSON data'}, status=400)

#     elif request.method == 'GET':
#         designations = Designation.objects.all()
#         designation_list = [{'id': desg.designation_id, 'name': desg.name} for desg in designations]

#         return JsonResponse({'designations': designation_list})

#     return JsonResponse({'error': 'Invalid request method'}, status=405)


# from django.http import JsonResponse
# from .models import Designation

# def get_designations(request):
#     """Fetch all designations for the dropdown in the Add Employee form."""
#     if request.method == 'GET':
#         designations = Designation.objects.all()
#         designation_list = [{'id': desg.designation_id, 'name': desg.name} for desg in designations]
#         return JsonResponse({'designations': designation_list})
    
#     return JsonResponse({'error': 'Invalid request method'}, status=405)







# views.py
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from loginapp.models import Token
from .models import Designation
import json

@csrf_exempt  # Remove this if using CSRF tokens in requests
def designation(request):
    auth_token = request.session.get('auth_token', None)
    if not auth_token:
         return JsonResponse({'error': 'No authentication token provided'}, status=401)
    
    try:
         token = Token.objects.get(token=auth_token)
         if token.is_expired():
             return JsonResponse({'error': 'Token has expired'}, status=401)
    except Token.DoesNotExist:
         return JsonResponse({'error': 'Invalid token'}, status=401)
    if request.method == 'POST':
        try:
            data = json.loads(request.body)
            action = data.get('action')
            
            if action == 'add':
                designation_id = data.get('id')
                designation_name = data.get('name')
                
                if Designation.objects.filter(designation_id=designation_id).exists():
                    return JsonResponse({'error': 'Designation ID already exists'}, status=400)
                
                designation = Designation.objects.create(
                    designation_id=designation_id,
                    name=designation_name
                )
                return JsonResponse({
                    'success': True,
                    'designation': {
                        'id': designation.designation_id,
                        'name': designation.name
                    }
                })
                
            elif action == 'edit':
                designation_id = data.get('id')
                new_name = data.get('name')
                
                try:
                    designation = Designation.objects.get(designation_id=designation_id)
                    designation.name = new_name
                    designation.save()
                    return JsonResponse({'success': True})
                except Designation.DoesNotExist:
                    return JsonResponse({'error': 'Designation not found'}, status=404)
                    
            elif action == 'delete':
                designation_id = data.get('id')
                
                try:
                    designation = Designation.objects.get(designation_id=designation_id)
                    designation.delete()
                    return JsonResponse({'success': True})
                except Designation.DoesNotExist:
                    return JsonResponse({'error': 'Designation not found'}, status=404)
                    
        except json.JSONDecodeError:
            return JsonResponse({'error': 'Invalid JSON data'}, status=400)
            
    elif request.method == 'GET':
        designations = Designation.objects.all()
        designation_list = [{'id': desg.designation_id, 'name': desg.name} 
                          for desg in designations]
        return render(request, "designation.html", {'designations': designation_list})
    
    return JsonResponse({'error': 'Invalid request method'}, status=405)

def get_designations(request):
    auth_token = request.session.get('auth_token', None)
    if not auth_token:
        return JsonResponse({'error': 'No authentication token provided'}, status=401)
    
    try:
        token = Token.objects.get(token=auth_token)
        if token.is_expired():
            return JsonResponse({'error': 'Token has expired'}, status=401)
    except Token.DoesNotExist:
        return JsonResponse({'error': 'Invalid token'}, status=401)
    
    if request.method == 'GET':
        designations = Designation.objects.all()
        designation_list = [{'id': desg.designation_id, 'name': desg.name} 
                          for desg in designations]
        return JsonResponse({'designations': designation_list})
    return JsonResponse({'error': 'Invalid request method'}, status=405)




# from django.shortcuts import render
# from django.http import JsonResponse
# from django.db.models import Q
# from loginapp.models import Token
# from .models import Employee  # Import Employee model

# def employee_overall_list(request):
#     # Check if the user is authenticated
#     if not request.user.is_authenticated:
#         return JsonResponse({'error': 'User is not authenticated'}, status=401)
    
#     # Retrieve the auth token from session
#     auth_token = request.session.get('auth_token', None)
    
#     # Token validation if provided
#     if auth_token:
#         try:
#             token = Token.objects.get(token=auth_token)
#             if token.is_expired():
#                 return JsonResponse({'error': 'Token has expired'}, status=401)
#         except Token.DoesNotExist:
#             return JsonResponse({'error': 'Invalid token'}, status=401)

#     # Get search query from request
#     search_query = request.GET.get('search', '')

#     # Query the Employee model
#     if search_query:
#         employees = Employee.objects.filter(
#             Q(first_name__icontains=search_query) |
#             Q(last_name__icontains=search_query) |
#             Q(email__icontains=search_query) |
#             Q(employee_code__icontains=search_query) |
#             Q(job_title__icontains=search_query)
#         )
#     else:
#         employees = Employee.objects.all()
    
#     # Prepare the context for the template
#     context = {
#         'token': auth_token,
#         'employees': employees,
#         'search_query': search_query
#     }
    
#     return render(request, 'employeelist.html', context)









# from django.shortcuts import render, get_object_or_404
# from django.http import JsonResponse
# from django.views.decorators.csrf import csrf_exempt
# from django.db import transaction
# from loginapp.models import Token  # Import Token model for authentication
# import json
# from .models import Employee, Leave, Department

# # Get Employee List
# def employee_list(request):
#     auth_token = request.session.get('auth_token')
    
#     if not auth_token:
#         return JsonResponse({'error': 'No authentication token provided'}, status=401)
    
#     try:
#         token = Token.objects.get(token=auth_token)
#         if token.is_expired():
#             return JsonResponse({'error': 'Token has expired'}, status=401)
#     except Token.DoesNotExist:
#         return JsonResponse({'error': 'Invalid token'}, status=401)

#     employees = Employee.objects.all().values(
#         'id', 'first_name', 'last_name', 'email', 'designation',
#         'employee_code', 'department', 'location', 'mobile_number'
#     )
    
#     return render(request, 'employeelist.html', {'employees': employees})


# # View Employee Details
# def view_employee(request, employee_id):
#     auth_token = request.session.get('auth_token')
    
#     if not auth_token:
#         return JsonResponse({'error': 'No authentication token provided'}, status=401)
    
#     try:
#         token = Token.objects.get(token=auth_token)
#         if token.is_expired():
#             return JsonResponse({'error': 'Token has expired'}, status=401)
#     except Token.DoesNotExist:
#         return JsonResponse({'error': 'Invalid token'}, status=401)
    
#     employee = get_object_or_404(Employee, id=employee_id)
#     leaves = Leave.objects.filter(employee=employee).values('leave_name', 'short_code', 'number_of_leaves')

#     employee_data = {
#         'id': employee.id,
#         'first_name': employee.first_name,
#         'last_name': employee.last_name,
#         'email': employee.email,
#         'designation': employee.designation,
#         'employee_code': employee.employee_code,
#         'job_title': employee.job_title,
#         'employee_type': employee.employee_type,
#         'department': employee.department,
#         'location': employee.location,
#         'mobile_number': employee.mobile_number,
#         'basic_salary': employee.basic_salary,
#         'hra': employee.hra,
#         'conveyance_allowance': employee.conveyance_allowance,
#         'medical_allowance': employee.medical_allowance,
#         'other_allowance': employee.other_allowance,
#         'bonus': employee.bonus,
#         'leaves': list(leaves),
#     }
    
#     return JsonResponse(employee_data)


# # Edit Employee Details
# @csrf_exempt
# def edit_employee(request, employee_id):
#     if request.method == 'POST':
#         try:
#             employee = get_object_or_404(Employee, id=employee_id)

#             data = json.loads(request.body)

#             employee.first_name = data.get('first_name', employee.first_name)
#             employee.last_name = data.get('last_name', employee.last_name)
#             employee.email = data.get('email', employee.email)
#             employee.designation = data.get('designation', employee.designation)
#             employee.employee_code = data.get('employee_code', employee.employee_code)
#             employee.job_title = data.get('job_title', employee.job_title)
#             employee.employee_type = data.get('employee_type', employee.employee_type)
#             employee.department = data.get('department', employee.department)
#             employee.location = data.get('location', employee.location)
#             employee.mobile_number = data.get('mobile_number', employee.mobile_number)
#             employee.basic_salary = data.get('basic_salary', employee.basic_salary)
#             employee.hra = data.get('hra', employee.hra)
#             employee.conveyance_allowance = data.get('conveyance_allowance', employee.conveyance_allowance)
#             employee.medical_allowance = data.get('medical_allowance', employee.medical_allowance)
#             employee.other_allowance = data.get('other_allowance', employee.other_allowance)
#             employee.bonus = data.get('bonus', employee.bonus)

#             employee.save()

#             return JsonResponse({'success': True, 'message': 'Employee updated successfully'})

#         except Exception as e:
#             return JsonResponse({'success': False, 'error': str(e)}, status=400)


# # Delete Employee
# @csrf_exempt
# def delete_employee(request, employee_id):
#     if request.method == 'DELETE':
#         try:
#             employee = get_object_or_404(Employee, id=employee_id)
#             employee.delete()
#             return JsonResponse({'success': True, 'message': 'Employee deleted successfully'})
        
#         except Exception as e:
#             return JsonResponse({'success': False, 'error': str(e)}, status=400)




from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.db.models import Q
from django.views.decorators.csrf import csrf_exempt
from django.db import transaction
import json

from loginapp.models import Token
from .models import Employee

def employee_overall_list(request):
    """Retrieve and display a list of employees, with search functionality."""
    
    # Check if the user is authenticated
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'User is not authenticated'}, status=401)
    
    # Retrieve the auth token from session
    auth_token = request.session.get('auth_token', None)
    
    # Token validation if provided
    if auth_token:
        try:
            token = Token.objects.get(token=auth_token)
            if token.is_expired():
                return JsonResponse({'error': 'Token has expired'}, status=401)
        except Token.DoesNotExist:
            return JsonResponse({'error': 'Invalid token'}, status=401)

    # Get search query from request
    search_query = request.GET.get('search', '')

    # Query the Employee model
    if search_query:
        employees = Employee.objects.filter(
            Q(first_name__icontains=search_query) |
            Q(last_name__icontains=search_query) |
            Q(email__icontains=search_query) |
            Q(employee_code__icontains=search_query) |
            Q(job_title__icontains=search_query)
        )
    else:
        employees = Employee.objects.all()
    
    # Prepare the context for the template
    context = {
        'token': auth_token,
        'employees': employees,
        'search_query': search_query
    }
    
    return render(request, 'employeelist.html', context)


def employee_details(request, employee_id):
    """Retrieve and return details of a specific employee."""
    
    employee = get_object_or_404(Employee, id=employee_id)
    
    data = {
        'status': 'success',
        'data': {
            'personal_info': {
                'first_name': employee.first_name,
                'last_name': employee.last_name,
                'email': employee.email,
                'phone': employee.mobile_number,
                'profile_picture': employee.electronic_signature.url if employee.electronic_signature else None,
                'signature': employee.esi_number,
                'languages': employee.employee_language,
            },
            'official_info': {
                'employee_code': employee.employee_code,
                'job_title': employee.job_title,
                'designation': employee.designation,
                'department': employee.department,
                'location': employee.location,
                'assigned_shift': employee.assigned_shift,
            },
            'dates': {
                'join_date': employee.join_date,
                'termination_date': employee.termination_date,
                'date_of_birth': employee.date_of_birth,
            }
        }
    }
    
    return JsonResponse(data)


@csrf_exempt
def update_employee(request, employee_id):
    """Update employee details."""
    
    if request.method != 'POST':
        return JsonResponse({'error': 'Invalid request method'}, status=405)

    employee = get_object_or_404(Employee, id=employee_id)
    
    try:
        data = json.loads(request.body)
        section = data.get('section', '')

        with transaction.atomic():
            if section == 'personal':
                employee.first_name = data.get('first_name', employee.first_name)
                employee.last_name = data.get('last_name', employee.last_name)
                employee.email = data.get('email', employee.email)
                employee.mobile_number = data.get('phone', employee.mobile_number)
                employee.employee_language = data.get('languages', employee.employee_language)
            
            elif section == 'official':
                employee.job_title = data.get('job_title', employee.job_title)
                employee.designation = data.get('designation', employee.designation)
                employee.department = data.get('department', employee.department)
                employee.location = data.get('location', employee.location)
                employee.assigned_shift = data.get('assigned_shift', employee.assigned_shift)

            elif section == 'dates':
                employee.join_date = data.get('join_date', employee.join_date)
                employee.termination_date = data.get('termination_date', employee.termination_date)
                employee.date_of_birth = data.get('date_of_birth', employee.date_of_birth)

            # Save the updated employee
            employee.save()

        return JsonResponse({'status': 'success', 'message': 'Employee updated successfully'})

    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)


@csrf_exempt
def delete_employee(request, employee_id):
    """Delete an employee record."""
    
    if request.method != 'POST':
        return JsonResponse({'error': 'Invalid request method'}, status=405)

    try:
        employee = get_object_or_404(Employee, id=employee_id)
        employee.delete()
        return JsonResponse({'status': 'success', 'message': 'Employee deleted successfully'})

    except Exception as e:
        return JsonResponse({'status': 'error', 'message': str(e)}, status=400)
