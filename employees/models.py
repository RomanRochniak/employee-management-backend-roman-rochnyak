from django.db import models

class Department(models.Model):
    name = models.CharField(max_length=120, unique=True)
    def __str__(self): return self.name

class Employee(models.Model):
    name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=30, blank=True)
    address = models.CharField(max_length=255, blank=True)
    date_joined = models.DateField()
    department = models.ForeignKey(Department, on_delete=models.CASCADE, related_name="employees")
    def __str__(self): return self.name
