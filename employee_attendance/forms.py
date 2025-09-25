# from django import forms
# from .models import Employee, Attendance, Leave

# class EmployeeForm(forms.ModelForm):
#     class Meta:
#         model = Employee
#         fields = ['emp_id', 'emp_name', 'department', 'designation']
#         widgets = {
#             'emp_id': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Employee ID'}),
#             'emp_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Employee Name'}),
#             'department': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Department'}),
#             'designation': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Designation'}),
#         }


# class AttendanceForm(forms.ModelForm):
#     class Meta:
#         model = Attendance
#         fields = ['employee', 'date', 'in_time', 'out_time', 'expected_time', 'status', 'work_hours', 'remarks']
#         widgets = {
#             'employee': forms.Select(attrs={'class': 'form-control'}),
#             'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
#             'in_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
#             'out_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
#             'expected_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
#             'status': forms.Select(choices=[('On time', 'On time'), ('Late', 'Late')], attrs={'class': 'form-control'}),
#             'work_hours': forms.NumberInput(attrs={'class': 'form-control', 'step': 0.1}),
#             'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 2, 'placeholder': 'Enter Remarks'}),
#         }


# class LeaveForm(forms.ModelForm):
#     class Meta:
#         model = Leave
#         fields = ['employee', 'leave_type', 'start_date', 'end_date', 'reason', 'status']
#         widgets = {
#             'employee': forms.Select(attrs={'class': 'form-control'}),
#             'leave_type': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Leave Type'}),
#             'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
#             'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
#             'reason': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Enter Reason'}),
#             'status': forms.Select(choices=[('APPROVED', 'Approved'), ('REJECTED', 'Rejected'), ('PENDING', 'Pending')], attrs={'class': 'form-control'}),
#         }






from django import forms
from loginapp.models import PresentData, LateData, LeavesData

class PresentAttendanceForm(forms.ModelForm):
    class Meta:
        model = PresentData
        fields = ['emp_id', 'emp_name', 'department', 'in_time', 'out_time', 'work_hours', 'remarks']

class LateAttendanceForm(forms.ModelForm):
    class Meta:
        model = LateData
        fields = ['emp_id', 'emp_name', 'department', 'date', 'in_time', 'out_time', 'status']

class LeaveRequestForm(forms.ModelForm):
    class Meta:
        model = LeavesData
        fields = ['emp_id', 'emp_name', 'department', 'designation', 'leave_type', 'start_date', 'end_date', 'reason']





