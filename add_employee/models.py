# from django.db import models
# from django.conf import settings

# # Create your models here.
# class Employee(models.Model):
#     user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="employee_profile")
#     employee_id = models.CharField(max_length=10, unique=True)
#     department = models.CharField(max_length=100)
#     designation = models.CharField(max_length=100)
#     date_of_joining = models.DateField()
#     contact_number = models.CharField(max_length=15)
#     emergency_contact_number = models.CharField(max_length=15, null=True, blank=True)
#     account_status = models.CharField(max_length=10, choices=[('Active', 'Active'), ('Inactive', 'Inactive')], default='Active')

#     def __str__(self):
#         return f"{self.user.name} - {self.designation}"



# from django.db import models

# class Employee(models.Model):
#     first_name = models.CharField(max_length=100,null=True, blank=True)
#     last_name = models.CharField(max_length=100,null=True, blank=True)
#     email = models.EmailField(unique=True)
#     password = models.CharField(max_length=255)
#     role = models.CharField(max_length=50)
#     employee_code = models.CharField(max_length=50, unique=True)
#     job_title = models.CharField(max_length=100,null=True, blank=True)
#     employee_type = models.CharField(max_length=50)
#     department = models.CharField(max_length=100)
#     employee_manager = models.CharField(max_length=100,null=True)
#     location = models.CharField(max_length=50)
#     notification_own = models.BooleanField(default=False)
#     notification_manager = models.BooleanField(default=False)
#     notification_admin = models.BooleanField(default=False)
#     address1 = models.CharField(max_length=255,null=True, blank=True)
#     address2 = models.CharField(max_length=255, null=True, blank=True)
#     country = models.CharField(max_length=100,null=True)
#     state = models.CharField(max_length=100,blank=True)
#     city = models.CharField(max_length=100,blank=True)
#     zip_code = models.CharField(max_length=20,blank=True)
#     mobile = models.CharField(max_length=20,blank=True)
#     emergency_contact = models.CharField(max_length=20)
#     gender = models.CharField(max_length=10)
#     join_date = models.DateField(null=True, blank=True)
#     termination_date = models.DateField(null=True, blank=True)
#     dob = models.DateField(null=True, blank=True)
#     language = models.CharField(max_length=100,null=True, blank=True)
#     basic = models.DecimalField(max_digits=10, decimal_places=2)
#     uan_number = models.CharField(max_length=50)
#     hra = models.DecimalField(max_digits=10, decimal_places=2)
#     bank_name = models.CharField(max_length=100,null=True)
#     company_allowance = models.DecimalField(max_digits=10, decimal_places=2)
#     account_number = models.CharField(max_length=20,null=True )
#     medical_allowance = models.DecimalField(max_digits=10, decimal_places=2)
#     esi_number = models.CharField(max_length=50,null=True, blank=True)
#     other_allowance = models.DecimalField(max_digits=10, decimal_places=2)
#     bonus = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)

#     def __str__(self):
#         return f'{self.first_name} {self.last_name}'


from django.db import models

class NotificationSetting(models.Model):
    employee = models.OneToOneField('Employee', on_delete=models.CASCADE, related_name='notification_setting')
    notification_to_own = models.BooleanField(default=False)
    notification_to_manager = models.BooleanField(default=False)
    notification_to_admin = models.BooleanField(default=False)

class Employee(models.Model):
    # EMP INFO
    first_name = models.CharField(max_length=100,null=True, blank=True)
    last_name = models.CharField(max_length=100,null=True, blank=True)
    email = models.EmailField(unique=True,null=True, blank=True)
    designation = models.CharField(max_length=100,null=True, blank=True)
    password = models.CharField(max_length=100,null=True, blank=True)
    
    # EMP OFFICIAL INFO
    employee_code = models.CharField(max_length=50, unique=True,null=True, blank=True)
    job_title = models.CharField(max_length=100,null=True, blank=True)
    employee_type = models.CharField(max_length=50,null=True, blank=True)
    department = models.CharField(max_length=100,null=True, blank=True)
    employee_manager = models.ForeignKey('self', null=True, blank=True, on_delete=models.SET_NULL)
    location = models.CharField(max_length=100,null=True, blank=True)
    assigned_shift = models.CharField(max_length=50,null=True, blank=True)
    notification_to_own = models.BooleanField(default=False)
    notification_to_manager = models.BooleanField(default=False)
    notification_to_admin = models.BooleanField(default=False)
    
    # PERSONAL INFO
    address1 = models.CharField(max_length=200, null=True, blank=True)
    address2 = models.CharField(max_length=200, blank=True)
    country = models.CharField(max_length=100,null=True, blank=True)
    state = models.CharField(max_length=100,null=True, blank=True)
    city = models.CharField(max_length=100,null=True, blank=True)
    zip_code = models.CharField(max_length=20,null=True, blank=True)
    mobile_number = models.CharField(max_length=20,null=True, blank=True)
    emergency_contact = models.CharField(max_length=20,null=True, blank=True)
    gender = models.CharField(max_length=20,null=True, blank=True)
    
    # DATES
    join_date = models.DateField(null=True, blank=True)
    termination_date = models.DateField(null=True, blank=True)
    date_of_birth = models.DateField(null=True, blank=True)
    electronic_signature = models.FileField(upload_to='signatures/', null=True, blank=True)
    employee_language = models.CharField(max_length=50,null=True, blank=True)
    
    # PAYROLL
    basic_salary = models.DecimalField(max_digits=10, decimal_places=2,null=True, blank=True)
    hra = models.DecimalField(max_digits=10, decimal_places=2,null=True, blank=True)
    conveyance_allowance = models.DecimalField(max_digits=10, decimal_places=2,null=True, blank=True)
    medical_allowance = models.DecimalField(max_digits=10, decimal_places=2,null=True, blank=True)
    other_allowance = models.DecimalField(max_digits=10, decimal_places=2,null=True, blank=True)
    bonus = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    uan_number = models.CharField(max_length=50,null=True, blank=True)
    bank_name = models.CharField(max_length=100,null=True, blank=True)
    account_number = models.CharField(max_length=50, null=True, blank=True)
    esi_number = models.CharField(max_length=50, null=True, blank=True)

class Leave(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    leave_name = models.CharField(max_length=100)
    short_code = models.CharField(max_length=20)
    number_of_leaves = models.PositiveIntegerField()



    
    def __str__(self):
        return f"{self.first_name} {self.last_name}"


    
 
class Department(models.Model):
    department_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name






from django.db import models

class Shift(models.Model):
    code = models.CharField(max_length=50, unique=True)
    name = models.CharField(max_length=100)
    in_time = models.TimeField()
    out_time = models.TimeField()
    hours = models.CharField(max_length=20)
    
    def __str__(self):
        return f"{self.name} ({self.code})"


class Designation(models.Model):
    designation_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name