from django.contrib import admin
from .models import Performance

@admin.register(Performance)
class PerformanceAdmin(admin.ModelAdmin):
    list_display = ("id", "employee", "rating", "review_date")
    list_filter = ("rating", "review_date")
    search_fields = ("employee__name", "employee__email")
    ordering = ("-review_date",)
