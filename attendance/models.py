from django.db import models
from employees.models import Employee

class Attendance(models.Model):
    PRESENT = "present"
    ABSENT = "absent"
    LATE = "late"
    STATUS_CHOICES = [(PRESENT,"Present"),(ABSENT,"Absent"),(LATE,"Late")]

    employee = models.ForeignKey(Employee, on_delete=models.CASCADE, related_name="attendance")
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    class Meta:
        unique_together = ("employee", "date")
