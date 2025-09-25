from django.db import models

# Create your models here.
from django.db import models
from django.contrib.auth.models import User

class Employee(models.Model):
    GENDER_CHOICES = [
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other')
    ]
    
    EMPLOYEE_TYPE_CHOICES = [
        ('FT', 'Full-Time'),
        ('PT', 'Part-Time'),
        ('CT', 'Contract')
    ]
    
    LOCATION_CHOICES = [
        ('IO', 'In-Office'),
        ('WFH', 'Work From Home'),
        ('HY', 'Hybrid')
    ]
    
    SHIFT_CHOICES = [
        ('GN', 'GENERAL'),
        ('NT', 'NIGHT'),
        ('RT', 'ROTATING')
    ]

    # Personal Information
    # user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='employee_profile')
    
    employee_code = models.CharField(max_length=10, unique=True)
    full_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    profile_picture = models.ImageField(upload_to='employee_profiles/', null=True, blank=True)
    date_of_birth = models.DateField()
    address = models.TextField()
    phone = models.CharField(max_length=15)
    emergency_contact = models.CharField(max_length=15)
    signature = models.ImageField(upload_to='signatures/', null=True, blank=True)
    languages = models.CharField(max_length=200)

    # Official Information
    department = models.CharField(max_length=50)
    job_title = models.CharField(max_length=50)
    designation = models.CharField(max_length=50)
    employee_type = models.CharField(max_length=2, choices=EMPLOYEE_TYPE_CHOICES)
    manager = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True)
    location = models.CharField(max_length=3, choices=LOCATION_CHOICES)
    shift = models.CharField(max_length=2, choices=SHIFT_CHOICES)

    # Dates
    joining_date = models.DateField()
    termination_date = models.DateField(null=True, blank=True)

    # Payroll Information
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2)
    hra = models.DecimalField(max_digits=10, decimal_places=2)
    conveyance_allowance = models.DecimalField(max_digits=10, decimal_places=2)
    medical_allowance = models.DecimalField(max_digits=10, decimal_places=2)
    other_allowance = models.DecimalField(max_digits=10, decimal_places=2)
    bonus = models.DecimalField(max_digits=10, decimal_places=2, default=0)

    # Bank Details
    bank_name = models.CharField(max_length=100)
    account_number = models.CharField(max_length=20)
    uan_number = models.CharField(max_length=20)
    esi_number = models.CharField(max_length=20)

    # Leave Balance
    sick_leave_balance = models.IntegerField(default=0)
    casual_leave_balance = models.IntegerField(default=0)
    earned_leave_balance = models.IntegerField(default=0)

    class Meta:
        ordering = ['employee_code']
