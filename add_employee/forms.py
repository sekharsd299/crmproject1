from django import forms
from .models import Employee, Leave

class EmployeeInfoForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['first_name', 'last_name', 'email', 'designation', 'password']
        widgets = {
            'password': forms.PasswordInput(),
        }

class EmployeeOfficialInfoForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['employee_code', 'job_title', 'employee_type', 'department',
                 'employee_manager', 'location', 'assigned_shift',
                 'notification_to_own', 'notification_to_manager', 'notification_to_admin']

class PersonalInfoForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['address1', 'address2', 'country', 'state', 'city', 'zip_code',
                 'mobile_number', 'emergency_contact', 'gender']

class DatesForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['join_date', 'termination_date', 'date_of_birth',
                 'electronic_signature', 'employee_language']
        widgets = {
            'join_date': forms.DateInput(attrs={'type': 'date'}),
            'termination_date': forms.DateInput(attrs={'type': 'date'}),
            'date_of_birth': forms.DateInput(attrs={'type': 'date'}),
        }

class PayrollForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = ['basic_salary', 'hra', 'conveyance_allowance',
                 'medical_allowance', 'other_allowance', 'bonus',
                 'uan_number', 'bank_name', 'account_number', 'esi_number']

class LeaveForm(forms.ModelForm):
    class Meta:
        model = Leave
        fields = ['leave_name', 'short_code', 'number_of_leaves']



from django import forms
from .models import Employee, Leave, NotificationSetting

class NotificationForm(forms.ModelForm):
    class Meta:
        model = NotificationSetting
        fields = ['notification_to_own', 'notification_to_manager', 'notification_to_admin']
