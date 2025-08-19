from rest_framework.viewsets import ModelViewSet
from .models import Employee, Department
from .serializers import EmployeeSerializer, DepartmentSerializer

class DepartmentViewSet(ModelViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    filterset_fields = ["name"]
    search_fields = ["name"]
    ordering_fields = ["name"]

class EmployeeViewSet(ModelViewSet):
    queryset = Employee.objects.select_related("department").all()
    serializer_class = EmployeeSerializer
    filterset_fields = ["department", "date_joined"]
    search_fields = ["name", "email"]
    ordering_fields = ["name", "date_joined"]
