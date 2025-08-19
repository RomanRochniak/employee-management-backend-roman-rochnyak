from django.contrib import admin
from django.urls import path, include
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

# Swagger (public, no auth for docs UI)
schema_view = get_schema_view(
    openapi.Info(
        title="Employee API",
        default_version="v1",
        description="CRUD APIs for Employees, Departments, Attendance, and Performance",
    ),
    public=True,
    permission_classes=[AllowAny],
    authentication_classes=[],
)

# Analytics views (JSON + charts page)
from .views import (
    charts_view,
    employees_per_department_data,
    monthly_attendance_data,
)

urlpatterns = [
    path("admin/", admin.site.urls),

    # App APIs
    path("api/", include("employees.urls")),
    path("api/", include("attendance.urls")),
    path("api/", include("performance.urls")),

    # JWT
    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    # Swagger
    path("swagger/", schema_view.with_ui("swagger", cache_timeout=0), name="swagger-ui"),

    # Analytics (bonus)
    path("charts/", charts_view, name="charts"),
    path("api/charts/employees-per-department/", employees_per_department_data, name="employees_per_department"),
    path("api/charts/monthly-attendance/", monthly_attendance_data, name="monthly_attendance"),
]
