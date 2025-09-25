# from django.shortcuts import render
# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework import status
# from django.db.models import Q
# from datetime import date
# from .models import Employee, Attendance, Leave, Token
# from .serializers import AttendanceSerializer, LeaveSerializer
# from .decorators import token_required
# from django.http import JsonResponse
# from loginapp.models import CustomUser
# from loginapp.models import Token
# from django.http import JsonResponse
# @api_view(['GET'])
# @token_required
# def check_token(request):
#     token_value = request.session.get('auth_token')
    
#     if token_value:
#         try:
#             token = Token.objects.get(token=token_value)
            
#             if token.is_expired():
#                 # Generate a new token and set it in session
#                 new_token = create_or_refresh_token(token.user)
#                 request.session['auth_token'] = new_token.token
#                 return JsonResponse({
#                     'message': 'Token refreshed',
#                     'new_token': new_token.token
#                 })
#             else:
#                 return JsonResponse({
#                     'message': 'Token is still valid',
#                     'token': token.token
#                 })
#         except Token.DoesNotExist:
#             return JsonResponse({'error': 'Invalid token'}, status=401)
    
#     return JsonResponse({'error': 'No token found'}, status=401)

# @api_view(['GET'])
# @token_required
# def present_list(request):
#     today = date.today()
#     search_term = request.GET.get('search', '')
    
#     queryset = Attendance.objects.filter(
#         date=today,
#         status='On time'
#     ).select_related('employee')
    
#     if search_term:
#         queryset = queryset.filter(
#             Q(employee__emp_name__icontains=search_term) |
#             Q(employee__department__icontains=search_term)
#         )
    
#     serializer = AttendanceSerializer(queryset, many=True)
#     return Response(serializer.data)

# @api_view(['GET'])
# @token_required
# def late_list(request):
#     today = date.today()
#     search_term = request.GET.get('search', '')
    
#     queryset = Attendance.objects.filter(
#         date=today,
#         status='Late'
#     ).select_related('employee')
    
#     if search_term:
#         queryset = queryset.filter(
#             Q(employee__emp_name__icontains=search_term) |
#             Q(employee__department__icontains=search_term)
#         )
    
#     serializer = AttendanceSerializer(queryset, many=True)
#     return Response(serializer.data)

# @api_view(['GET'])
# @token_required
# def leave_list(request):
#     today = date.today()
#     search_term = request.GET.get('search', '')
    
#     queryset = Leave.objects.filter(
#         start_date__lte=today,
#         end_date__gte=today
#     ).select_related('employee')
    
#     if search_term:
#         queryset = queryset.filter(
#             Q(employee__emp_name__icontains=search_term) |
#             Q(employee__department__icontains=search_term)
#         )
    
#     serializer = LeaveSerializer(queryset, many=True)
#     return Response(serializer.data)

# @api_view(['GET'])
# @token_required
# def dashboard_stats(request):
#     today = date.today()
    
#     total_present = Attendance.objects.filter(
#         date=today,
#         status='On time'
#     ).count()
    
#     total_late = Attendance.objects.filter(
#         date=today,
#         status='Late'
#     ).count()
    
#     total_leaves = Leave.objects.filter(
#         start_date__lte=today,
#         end_date__gte=today
#     ).count()
    
#     return Response({
#         'total_present': total_present,
#         'total_late': total_late,
#         'total_leaves': total_leaves
#     })




# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework import status
# from django.db.models import Q
# from datetime import date
# from loginapp.models import CustomUser
# from loginapp.models import Token
# from django.http import JsonResponse
# from .models import Employee, Attendance, Leave
# from .serializers import AttendanceSerializer, LeaveSerializer
# from django.http import JsonResponse

# def check_authentication(request):
#     """
#     Helper function to check token authentication.
#     """
#     auth_token = request.session.get('auth_token', None)
#     if auth_token:
#         try:
#             token = Token.objects.get(token=auth_token)
#             if token.is_expired():
#                 return JsonResponse({'error': 'Token has expired'}, status=401)
#         except Token.DoesNotExist:
#             return JsonResponse({'error': 'Invalid token'}, status=401)
#     else:
#         return JsonResponse({'error': 'No authentication token provided'}, status=401)

# @api_view(['GET'])
# def present_list(request):
#     # Token authentication check
#     auth_check = check_authentication(request)
#     if isinstance(auth_check, JsonResponse):
#         return auth_check

#     today = date.today()
#     search_term = request.GET.get('search', '')

#     queryset = Attendance.objects.filter(
#         date=today,
#         status='On time'
#     ).select_related('employee')

#     if search_term:
#         queryset = queryset.filter(
#             Q(employee__emp_name__icontains=search_term) |
#             Q(employee__department__icontains=search_term)
#         )

#     serializer = AttendanceSerializer(queryset, many=True)
#     return Response(serializer.data)

# @api_view(['GET'])
# def late_list(request):
#     # Token authentication check
#     auth_check = check_authentication(request)
#     if isinstance(auth_check, JsonResponse):
#         return auth_check

#     today = date.today()
#     search_term = request.GET.get('search', '')

#     queryset = Attendance.objects.filter(
#         date=today,
#         status='Late'
#     ).select_related('employee')

#     if search_term:
#         queryset = queryset.filter(
#             Q(employee__emp_name__icontains=search_term) |
#             Q(employee__department__icontains=search_term)
#         )

#     serializer = AttendanceSerializer(queryset, many=True)
#     return Response(serializer.data)

# @api_view(['GET'])
# def leave_list(request):
#     # Token authentication check
#     auth_check = check_authentication(request)
#     if isinstance(auth_check, JsonResponse):
#         return auth_check

#     today = date.today()
#     search_term = request.GET.get('search', '')

#     queryset = Leave.objects.filter(
#         start_date__lte=today,
#         end_date__gte=today
#     ).select_related('employee')

#     if search_term:
#         queryset = queryset.filter(
#             Q(employee__emp_name__icontains=search_term) |
#             Q(employee__department__icontains=search_term)
#         )

#     serializer = LeaveSerializer(queryset, many=True)
#     return Response(serializer.data)

# @api_view(['GET'])
# def dashboard_stats(request):
#     # Token authentication check
#     auth_check = check_authentication(request)
#     if isinstance(auth_check, JsonResponse):
#         return auth_check

#     today = date.today()

#     total_present = Attendance.objects.filter(
#         date=today,
#         status='On time'
#     ).count()

#     total_late = Attendance.objects.filter(
#         date=today,
#         status='Late'
#     ).count()

#     total_leaves = Leave.objects.filter(
#         start_date__lte=today,
#         end_date__gte=today
#     ).count()

#     # Additional context for dashboard rendering
#     auth_token = request.session.get('auth_token', None)
#     user = request.session.get('user', 'Unknown User')  # Fetch user from session
#     start_date = request.GET.get('start_date', str(today))
#     end_date = request.GET.get('end_date', str(today))

#     return JsonResponse({
#         'dashboard_stats': {
#             'total_present': total_present,
#             'total_late': total_late,
#             'total_leaves': total_leaves
#         },
#         'context': {
#             'user': user,
#             'token': auth_token,
#             'start_date': start_date,
#             'end_date': end_date
#         }
#     })



# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from rest_framework import status
# from django.db.models import Q
# from datetime import date
# from django.http import JsonResponse
# from .models import Employee, Attendance, Leave
# from .serializers import AttendanceSerializer, LeaveSerializer
# from loginapp.models import CustomUser
# from loginapp.models import Token
# def check_authentication(request):
#     """
#     Helper function to check token authentication.
#     """
#     auth_token = request.session.get('auth_token', None)
#     if auth_token:
#         try:
#             token = Token.objects.get(token=auth_token)
#             if token.is_expired():
#                 return JsonResponse({'error': 'Token has expired'}, status=401)
#         except Token.DoesNotExist:
#             return JsonResponse({'error': 'Invalid token'}, status=401)
#     else:
#         return JsonResponse({'error': 'No authentication token provided'}, status=401)

# @api_view(['GET'])
# def employee_attendance(request):
#     """
#     Unified API to handle present, late, leave, and stats data.
#     Query Params:
#       - type: 'present', 'late', 'leaves', 'stats'
#       - search: Search term for filtering
#     """
#     # Token authentication check
#     auth_check = check_authentication(request)
#     if isinstance(auth_check, JsonResponse):
#         return auth_check

#     today = date.today()
#     data_type = request.GET.get('type', 'stats')  # Default to 'stats' if no type is provided
#     search_term = request.GET.get('search', '')

#     if data_type == 'present':
#         queryset = Attendance.objects.filter(
#             date=today,
#             status='On time'
#         ).select_related('employee')

#         if search_term:
#             queryset = queryset.filter(
#                 Q(employee__emp_name__icontains=search_term) |
#                 Q(employee__department__icontains=search_term)
#             )

#         serializer = AttendanceSerializer(queryset, many=True)
#         return Response({'type': 'present', 'data': serializer.data}, status=status.HTTP_200_OK)

#     elif data_type == 'late':
#         queryset = Attendance.objects.filter(
#             date=today,
#             status='Late'
#         ).select_related('employee')

#         if search_term:
#             queryset = queryset.filter(
#                 Q(employee__emp_name__icontains=search_term) |
#                 Q(employee__department__icontains=search_term)
#             )

#         serializer = AttendanceSerializer(queryset, many=True)
#         return Response({'type': 'late', 'data': serializer.data}, status=status.HTTP_200_OK)

#     elif data_type == 'leaves':
#         queryset = Leave.objects.filter(
#             start_date__lte=today,
#             end_date__gte=today
#         ).select_related('employee')

#         if search_term:
#             queryset = queryset.filter(
#                 Q(employee__emp_name__icontains=search_term) |
#                 Q(employee__department__icontains=search_term)
#             )

#         serializer = LeaveSerializer(queryset, many=True)
#         return Response({'type': 'leaves', 'data': serializer.data}, status=status.HTTP_200_OK)

#     elif data_type == 'stats':
#         total_present = Attendance.objects.filter(
#             date=today,
#             status='On time'
#         ).count()

#         total_late = Attendance.objects.filter(
#             date=today,
#             status='Late'
#         ).count()

#         total_leaves = Leave.objects.filter(
#             start_date__lte=today,
#             end_date__gte=today
#         ).count()

#         return JsonResponse({
#             'type': 'stats',
#             'data': {
#                 'total_present': total_present,
#                 'total_late': total_late,
#                 'total_leaves': total_leaves
#             }
#         })

#     else:
#         return JsonResponse({'error': 'Invalid type parameter'}, status=400)

# from django.shortcuts import render
# from django.db.models import Q
# from rest_framework.decorators import api_view
# from rest_framework.response import Response
# from django.utils import timezone
# from datetime import date
# from .models import Employee, Attendance, Leave
# from .serializers import AttendanceSerializer, LeaveSerializer

# def attendance_dashboard(request):
#     """View for rendering the attendance dashboard template"""
#     return render(request, 'employee_attendance.html')

# @api_view(['GET'])
# def get_attendance_data(request):
#     """API endpoint for getting attendance data"""
#     today = date.today()
#     data_type = request.GET.get('type', 'present')
#     search_term = request.GET.get('search', '')
    
#     try:
#         if data_type == 'present':
#             queryset = Attendance.objects.filter(
#                 date=today,
#                 status='On time'
#             ).select_related('employee')
            
#             if search_term:
#                 queryset = queryset.filter(
#                     Q(employee__emp_name__icontains=search_term) |
#                     Q(employee__department__icontains=search_term)
#                 )
            
#             serializer = AttendanceSerializer(queryset, many=True)
#             return Response({
#                 'status': 'success',
#                 'type': 'present',
#                 'data': serializer.data
#             })
            
#         elif data_type == 'late':
#             queryset = Attendance.objects.filter(
#                 date=today,
#                 status='Late'
#             ).select_related('employee')
            
#             if search_term:
#                 queryset = queryset.filter(
#                     Q(employee__emp_name__icontains=search_term) |
#                     Q(employee__department__icontains=search_term)
#                 )
            
#             serializer = AttendanceSerializer(queryset, many=True)
#             return Response({
#                 'status': 'success',
#                 'type': 'late',
#                 'data': serializer.data
#             })
            
#         elif data_type == 'leaves':
#             queryset = Leave.objects.filter(
#                 start_date__lte=today,
#                 end_date__gte=today
#             ).select_related('employee')
            
#             if search_term:
#                 queryset = queryset.filter(
#                     Q(employee__emp_name__icontains=search_term) |
#                     Q(employee__department__icontains=search_term)
#                 )
            
#             serializer = LeaveSerializer(queryset, many=True)
#             return Response({
#                 'status': 'success',
#                 'type': 'leaves',
#                 'data': serializer.data
#             })
            
#         elif data_type == 'stats':
#             total_present = Attendance.objects.filter(
#                 date=today,
#                 status='On time'
#             ).count()
            
#             total_late = Attendance.objects.filter(
#                 date=today,
#                 status='Late'
#             ).count()
            
#             total_leaves = Leave.objects.filter(
#                 start_date__lte=today,
#                 end_date__gte=today
#             ).count()
            
#             return Response({
#                 'status': 'success',
#                 'type': 'stats',
#                 'data': {
#                     'total_present': total_present,
#                     'total_late': total_late,
#                     'total_leaves': total_leaves
#                 }
#             })
            
#     except Exception as e:
#         return Response({
#             'status': 'error',
#             'message': str(e)
#         }, status=500)
    

# from rest_framework.views import APIView
# from rest_framework.response import Response
# from rest_framework import status
# from django.db.models import Q
# from datetime import date
# from loginapp.models import Token
# from .models import Employee, Attendance, Leave
# from .serializers import AttendanceSerializer, LeaveSerializer

# class EmployeeAttendanceView(APIView):
#     def check_authentication(self, request):
#         """Helper method to check token authentication."""
#         auth_token = request.session.get('auth_token')
#         if not auth_token:
#             return False
        
#         try:
#             token = Token.objects.get(token=auth_token)
#             return not token.is_expired()
#         except Token.DoesNotExist:
#             return False

#     def get(self, request):
#         """Handle attendance data retrieval with token authentication."""
#         if not self.check_authentication(request):
#             return Response({'error': 'Authentication failed'}, status=status.HTTP_401_UNAUTHORIZED)

#         today = date.today()
#         data_type = request.GET.get('type', 'stats')
#         search_term = request.GET.get('search', '')

#         try:
#             if data_type == 'present':
#                 queryset = Attendance.objects.filter(
#                     date=today,
#                     status='On time'
#                 ).select_related('employee')

#                 if search_term:
#                     queryset = queryset.filter(
#                         Q(employee__emp_name__icontains=search_term) |
#                         Q(employee__department__icontains=search_term)
#                     )

#                 serializer = AttendanceSerializer(queryset, many=True)
#                 return Response({'type': 'present', 'data': serializer.data}, status=status.HTTP_200_OK)

#             elif data_type == 'late':
#                 queryset = Attendance.objects.filter(
#                     date=today,
#                     status='Late'
#                 ).select_related('employee')

#                 if search_term:
#                     queryset = queryset.filter(
#                         Q(employee__emp_name__icontains=search_term) |
#                         Q(employee__department__icontains=search_term)
#                     )

#                 serializer = AttendanceSerializer(queryset, many=True)
#                 return Response({'type': 'late', 'data': serializer.data}, status=status.HTTP_200_OK)

#             elif data_type == 'leaves':
#                 queryset = Leave.objects.filter(
#                     start_date__lte=today,
#                     end_date__gte=today
#                 ).select_related('employee')

#                 if search_term:
#                     queryset = queryset.filter(
#                         Q(employee__emp_name__icontains=search_term) |
#                         Q(employee__department__icontains=search_term)
#                     )

#                 serializer = LeaveSerializer(queryset, many=True)
#                 return Response({'type': 'leaves', 'data': serializer.data}, status=status.HTTP_200_OK)

#             elif data_type == 'stats':
#                 total_present = Attendance.objects.filter(date=today, status='On time').count()
#                 total_late = Attendance.objects.filter(date=today, status='Late').count()
#                 total_leaves = Leave.objects.filter(start_date__lte=today, end_date__gte=today).count()

#                 return Response({
#                     'type': 'stats',
#                     'data': {
#                         'total_present': total_present,
#                         'total_late': total_late,
#                         'total_leaves': total_leaves
#                     }
#                 }, status=status.HTTP_200_OK)

#             else:
#                 return Response({'error': 'Invalid type parameter'}, status=status.HTTP_400_BAD_REQUEST)

#         except Exception as e:
#             return Response({'error': str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)



# from django.shortcuts import render
# from loginapp.models import CustomUser
# from loginapp.models import Token
# from django.http import JsonResponse
# def employee_attendences(request):
#     # if request.method == "POST":
#     #     form = CustomUserCreationForm(request.POST)
#     #     if form.is_valid():
#     #         user = form.save(commit=False)
#     #         user.set_password(form.cleaned_data['password1'])
#     #         user.save()
#     #         login(request, user)
#     #         return redirect('home')  # Replace 'home' with your desired URL
#     # else:
#     #     form = CustomUserCreationForm()
#     auth_token = request.session.get('auth_token', None)
#     user = CustomUser.objects.get(id=request.user.id)
#     if auth_token:
#         try:
#             token = Token.objects.get(token=auth_token)
#             if token.is_expired():
#                 return JsonResponse({'error': 'Token has expired'}, status=401)
#         except Token.DoesNotExist:
#             return JsonResponse({'error': 'Invalid token'}, status=401)
#     context = {
#         "token":auth_token,
#     }
    
#     return render(request, 'employee_attendance.html',context)

from django.shortcuts import render
from loginapp.models import CustomUser, Token
from django.http import JsonResponse


def employee_attendances(request):
    auth_token = request.session.get('auth_token', None)

    if auth_token:
        try:
            token = Token.objects.get(token=auth_token)
            if token.is_expired():
                return JsonResponse({'error': 'Token has expired'}, status=401)
        except Token.DoesNotExist:
            return JsonResponse({'error': 'Invalid token'}, status=401)

        # Get employee data based on the authenticated user
        user = CustomUser.objects.get(id=request.user.id)
        present_data = user.present_data.all()
        late_data = user.late_data.all()
        leaves_data = user.leaves_data.all()

        # Prepare the data for the frontend
        present_data_list = list(present_data.values('emp_id', 'emp_name', 'department', 'in_time', 'out_time', 'work_hours', 'remarks'))
        late_data_list = list(late_data.values('emp_id', 'emp_name', 'department', 'date', 'in_time', 'out_time', 'status'))
        leaves_data_list = list(leaves_data.values('emp_id', 'emp_name', 'department', 'designation', 'leave_type', 'start_date', 'end_date', 'reason', 'approval'))

        context = {
            'present_data': present_data_list,
            'late_data': late_data_list,
            'leaves_data': leaves_data_list,
        }

        return render(request, 'employee_attendance.html', context)
    else:
        return JsonResponse({'error': 'Unauthorized'}, status=401)