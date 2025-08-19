from django.contrib import admin
from .models import Department, Employee

@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)
    ordering = ("name",)

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "email", "department", "date_joined")
    list_filter = ("department", "date_joined")
    search_fields = ("name", "email", "phone", "address")
    ordering = ("-date_joined",)

from django.contrib import admin as _admin
_admin.site.site_header = "Employee Management Admin"
_admin.site.site_title = "Employee Admin"
_admin.site.index_title = "Dashboard"