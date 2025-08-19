from rest_framework.viewsets import ModelViewSet
from .models import Performance
from .serializers import PerformanceSerializer

class PerformanceViewSet(ModelViewSet):
    queryset = Performance.objects.select_related("employee").all()
    serializer_class = PerformanceSerializer
    filterset_fields = ["employee", "rating", "review_date"]
    ordering_fields = ["review_date", "rating"]
