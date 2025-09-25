from django import forms

class LeaveForm(forms.Form):
    EMPLOYEE_CHOICES = [
        ('Somasekhar', 'Somasekhar'),
        # Add more employees as needed
    ]
    MONTH_CHOICES = [
        ('Janauary 2024', 'December 2024'),
        # Add more months as needed
    ]
    employee_name = forms.ChoiceField(choices=EMPLOYEE_CHOICES, label="Employee Name")
    month = forms.ChoiceField(choices=MONTH_CHOICES, label="Month")

