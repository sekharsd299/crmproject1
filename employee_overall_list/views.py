# from django.shortcuts import render

# from loginapp.models import CustomUser
# from loginapp.models import Token
# from django.http import JsonResponse
# from django.core.exceptions import ObjectDoesNotExist
# def employee_overall_list(request):
#     # Optional: Retrieve token from session
#     auth_token = request.session.get('auth_token', None)
#     user = CustomUser.objects.get(id=request.user.id)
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
#     return render(request, 'employeelist.html',context)
    

    




# from django.shortcuts import render
# from loginapp.models import CustomUser, Token
# from django.http import JsonResponse
# from django.core.exceptions import ObjectDoesNotExist

# def employee_overall_list(request):
#     # Retrieve token from session (if available)
#     auth_token = request.session.get('auth_token', None)

#     # Handle unauthenticated users
#     if not request.user.is_authenticated:
#         return JsonResponse({'error': 'User not authenticated'}, status=401)

#     try:
#         # Get the current user
#         user = CustomUser.objects.get(id=request.user.id)
#     except CustomUser.DoesNotExist:
#         return JsonResponse({'error': 'User not found'}, status=404)

#     # Validate the token (if available)
#     if auth_token:
#         try:
#             token = Token.objects.get(token=auth_token)
#             if token.is_expired():
#                 return JsonResponse({'error': 'Token has expired'}, status=401)
#         except Token.DoesNotExist:
#             return JsonResponse({'error': 'Invalid token'}, status=401)

#     # Pass data to the template if needed
#     context = {
#         'token': auth_token,
#         'user': user,
#     }
#     return render(request, 'employeelist.html', context)

# from django.shortcuts import render
# from django.http import JsonResponse
# from loginapp.models import CustomUser, Token
# from django.core.exceptions import ObjectDoesNotExist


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

#             # Check if the token is expired
#             if token.is_expired():
#                 return JsonResponse({'error': 'Token has expired'}, status=401)
#         except Token.DoesNotExist:
#             return JsonResponse({'error': 'Invalid token'}, status=401)

#     # Retrieve the list of employees (example assumes all users are employees)
#     employees = CustomUser.objects.all()

#     # Prepare the context for the template
#     context = {
#         'token': auth_token,
#         'employees': employees,  # Pass the employee list to the template
#     }

#     return render(request, 'employeelist.html', context)


# from django.shortcuts import render, get_object_or_404
# from django.http import JsonResponse
# from django.db.models import Q
# from loginapp.models import CustomUser, Token
# from django.core.exceptions import ObjectDoesNotExist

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
            
#             # Check if the token is expired
#             if token.is_expired():
#                 return JsonResponse({'error': 'Token has expired'}, status=401)
#         except Token.DoesNotExist:
#             return JsonResponse({'error': 'Invalid token'}, status=401)

#     # Get search query from request
#     search_query = request.GET.get('search', '')
    
#     # Query the employees with search filter if provided
#     if search_query:
#         employees = CustomUser.objects.filter(
#             Q(full_name__icontains=search_query) |
#             Q(employee_code__icontains=search_query) |
#             Q(department__icontains=search_query) |
#             Q(email__icontains=search_query)
#         )
#     else:
#         employees = CustomUser.objects.all()
    
#     # Prepare the context for the template
#     context = {
#         'token': auth_token,
#         'employees': employees,
#         'search_query': search_query
#     }
    
#     return render(request, 'employeelist.html', context)

# def get_employee_details(request, employee_id):
#     # Authentication check
#     if not request.user.is_authenticated:
#         return JsonResponse({'error': 'User is not authenticated'}, status=401)
    
#     # Token validation
#     auth_token = request.session.get('auth_token', None)
#     if auth_token:
#         try:
#             token = Token.objects.get(token=auth_token)
#             if token.is_expired():
#                 return JsonResponse({'error': 'Token has expired'}, status=401)
#         except Token.DoesNotExist:
#             return JsonResponse({'error': 'Invalid token'}, status=401)
    
#     try:
#         employee = CustomUser.objects.get(id=employee_id)
#         data = {
#             'personal_info': {
#                 'full_name': employee.full_name,
#                 'gender': employee.get_gender_display(),
#                 'email': employee.email,
#                 'address': employee.address,
#                 'emergency_contact': employee.emergency_contact,
#                 'languages': employee.languages,
#                 'profile_picture': employee.profile_picture.url if hasattr(employee, 'profile_picture') and employee.profile_picture else None,
#             },
#             'official_info': {
#                 'employee_code': employee.employee_code,
#                 'job_title': employee.job_title,
#                 'department': employee.department,
#                 'designation': employee.designation,
#                 'location': employee.get_location_display() if hasattr(employee, 'get_location_display') else employee.location,
#                 'shift': employee.get_shift_display() if hasattr(employee, 'get_shift_display') else employee.shift,
#             },
#             'dates': {
#                 'joining_date': employee.joining_date.strftime('%Y-%m-%d') if employee.joining_date else None,
#                 'date_of_birth': employee.date_of_birth.strftime('%Y-%m-%d') if employee.date_of_birth else None,
#             }
#         }
#         return JsonResponse({'status': 'success', 'data': data})
#     except CustomUser.DoesNotExist:
#         return JsonResponse({'error': 'Employee not found'}, status=404)

# def update_employee_section(request, employee_id):
#     # Authentication check
#     if not request.user.is_authenticated:
#         return JsonResponse({'error': 'User is not authenticated'}, status=401)
    
#     # Token validation
#     auth_token = request.session.get('auth_token', None)
#     if auth_token:
#         try:
#             token = Token.objects.get(token=auth_token)
#             if token.is_expired():
#                 return JsonResponse({'error': 'Token has expired'}, status=401)
#         except Token.DoesNotExist:
#             return JsonResponse({'error': 'Invalid token'}, status=401)

#     if request.method != 'POST':
#         return JsonResponse({'error': 'Method not allowed'}, status=405)
    
#     try:
#         employee = CustomUser.objects.get(id=employee_id)
#         section = request.POST.get('section')
#         data = request.POST.dict()
        
#         # Remove non-field data from the dictionary
#         data.pop('section', None)
#         data.pop('csrfmiddlewaretoken', None)
        
#         # Update the fields based on the section
#         for field, value in data.items():
#             if hasattr(employee, field):
#                 setattr(employee, field, value)
        
#         employee.save()
#         return JsonResponse({
#             'status': 'success', 
#             'message': f'{section.title()} information updated successfully'
#         })
#     except CustomUser.DoesNotExist:
#         return JsonResponse({'error': 'Employee not found'}, status=404)
#     except Exception as e:
#         return JsonResponse({'error': str(e)}, status=400)

# def delete_employee(request, employee_id):
#     # Authentication check
#     if not request.user.is_authenticated:
#         return JsonResponse({'error': 'Employee Deleted succesfully'}, status=401)
    
#     # Token validation
#     auth_token = request.session.get('auth_token', None)
#     if auth_token:
#         try:
#             token = Token.objects.get(token=auth_token)
#             if token.is_expired():
#                 return JsonResponse({'error': 'Token has expired'}, status=401)
#         except Token.DoesNotExist:
#             return JsonResponse({'error': 'Invalid token'}, status=401)

#     if request.method != 'POST':
#         return JsonResponse({'error': 'Method not allowed'}, status=405)
    
#     try:
#         employee = CustomUser.objects.get(id=employee_id)
#         employee.delete()
#         return JsonResponse({
#             'status': 'success',
#             'message': 'Employee deleted successfully'
#         })
#     except CustomUser.DoesNotExist:
#         return JsonResponse({'error': 'Employee not found'}, status=404)




# from django.shortcuts import render
# from django.http import JsonResponse
# from django.db.models import Q
# from loginapp.models import Token
# from add_employee.models import Employee  # Import Employee model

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
