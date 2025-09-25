from django.db import models

class LeaveData(models.Model):
    employee_name = models.CharField(max_length=100)
    date_range = models.CharField(max_length=100)  # e.g., "1 NOV 2024 TO 30 NOV 2024"
    available_leaves = models.IntegerField(default=0)
    consumed_leaves = models.IntegerField(default=0)
    sick_leaves = models.IntegerField(default=0)
    casual_leaves = models.IntegerField(default=0)
    earned_leaves = models.IntegerField(default=0)
    working_days = models.IntegerField(default=0)
    weekly_offs = models.IntegerField(default=0)
    public_holidays = models.IntegerField(default=0)
    time_offs = models.IntegerField(default=0)

    def __str__(self):
        return self.employee_name
