from rest_framework import serializers
from .models import Performance

class PerformanceSerializer(serializers.ModelSerializer):
    employee_name = serializers.ReadOnlyField(source="employee.name")
    class Meta:
        model = Performance
        fields = "__all__"
