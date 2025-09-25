# # serializers.py
# from rest_framework import serializers
# from .models import Employee, Attendance, Leave

# class EmployeeSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Employee
#         fields = ['emp_id', 'emp_name', 'department', 'designation']

# class AttendanceSerializer(serializers.ModelSerializer):
#     # Nested employee details
#     emp_id = serializers.CharField(source='employee.emp_id')
#     emp_name = serializers.CharField(source='employee.emp_name')
#     department = serializers.CharField(source='employee.department')

#     class Meta:
#         model = Attendance
#         fields = [
#             'emp_id',
#             'emp_name',
#             'department',
#             'date',
#             'in_time',
#             'out_time',
#             'expected_time',
#             'status',
#             'work_hours',
#             'remarks'
#         ]

# class LeaveSerializer(serializers.ModelSerializer):
#     # Nested employee details
#     emp_id = serializers.CharField(source='employee.emp_id')
#     emp_name = serializers.CharField(source='employee.emp_name')
#     department = serializers.CharField(source='employee.department')
#     designation = serializers.CharField(source='employee.designation')

#     class Meta:
#         model = Leave
#         fields = [
#             'emp_id',
#             'emp_name',
#             'department',
#             'designation',
#             'leave_type',
#             'start_date',
#             'end_date',
#             'reason',
#             'status'
#         ]

# # Optional: Create serializers for write operations if needed
# class AttendanceWriteSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Attendance
#         fields = [
#             'employee',
#             'date',
#             'in_time',
#             'out_time',
#             'expected_time',
#             'status',
#             'work_hours',
#             'remarks'
#         ]

# class LeaveWriteSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Leave
#         fields = [
#             'employee',
#             'leave_type',
#             'start_date',
#             'end_date',
#             'reason',
#             'status'
#         ]