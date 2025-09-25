

# from django.db import models

# class Employee(models.Model):
#     emp_id = models.CharField(max_length=10, primary_key=True)
#     emp_name = models.CharField(max_length=100)
#     department = models.CharField(max_length=50)
#     designation = models.CharField(max_length=100)

#     class Meta:
#         db_table = 'employee'

# class Attendance(models.Model):
#     employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
#     date = models.DateField()
#     in_time = models.TimeField()
#     out_time = models.TimeField()
#     expected_time = models.TimeField()
#     status = models.CharField(max_length=20)  # 'On time', 'Late'
#     work_hours = models.DecimalField(max_digits=4, decimal_places=2)
#     remarks = models.CharField(max_length=200)

#     class Meta:
#         db_table = 'attendance'

# class Leave(models.Model):
#     employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
#     leave_type = models.CharField(max_length=50)
#     start_date = models.DateField()
#     end_date = models.DateField()
#     reason = models.TextField(null=True, blank=True)
#     status = models.CharField(max_length=20)  # 'APPROVED', 'REJECTED', 'PENDING'

#     class Meta:
#         db_table = 'leave'



from django.db import models



class PresentData(models.Model):
    emp_id = models.CharField(max_length=50)
    emp_name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    in_time = models.TimeField()
    out_time = models.TimeField()
    work_hours = models.CharField(max_length=50)
    remarks = models.CharField(max_length=100)
    

class LateData(models.Model):
    emp_id = models.CharField(max_length=50)
    emp_name = models.CharField(max_length=100)
    department = models.CharField(max_length=100)
    date = models.DateField()
    in_time = models.TimeField()
    out_time = models.TimeField()
    status = models.CharField(max_length=100)
    

class LeavesData(models.Model):
    emp_id = models.CharField(max_length=50)
    emp_name = models.CharField(max_length=100)
    department = models.CharField(max_length=50)
    designation = models.CharField(max_length=100)
    leave_type = models.CharField(max_length=100)
    start_date = models.DateField()
    end_date = models.DateField()
    reason = models.TextField()
    approval = models.CharField(max_length=100)
    