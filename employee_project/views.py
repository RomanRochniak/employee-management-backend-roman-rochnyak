from datetime import date
from django.shortcuts import render
from django.http import JsonResponse
from django.db.models import Count
from django.db.models.functions import TruncMonth

from employees.models import Employee
from attendance.models import Attendance


def charts_view(request):
    """
    Render a simple Chart.js dashboard.
    """
    return render(request, "charts.html")


def employees_per_department_data(request):
    """
    Pie chart data: number of employees per department.
    Safe approach via Employee -> values/annotate (no reliance on related_name).
    """
    qs = (
        Employee.objects
        .values("department__name")
        .annotate(total=Count("id"))
        .order_by("department__name")
    )
    # FIX: list comprehension (previously row was undefined)
    labels = [(row["department__name"] or "Unassigned") for row in qs]
    data = [row["total"] for row in qs]
    return JsonResponse({"labels": labels, "data": data})


def _month_range(last_months: int = 6):
    """
    Helper: returns a list of first-day-of-month dates for the last N months (including current month).
    """
    # build a descending list, then reverse to chronological order
    months = []
    today = date.today()
    y, m = today.year, today.month
    for _ in range(last_months):
        months.append(date(y, m, 1))
        # step one month back
        m -= 1
        if m == 0:
            m = 12
            y -= 1
    months.reverse()
    return months


def monthly_attendance_data(request):
    """
    Bar chart data: monthly attendance overview (present/absent/late) for the last 6 months.
    Assumes Attendance.status choices are lower-case: 'present', 'absent', 'late'.
    """
    months = _month_range(6)
    start = months[0]
    end = months[-1].replace(day=28)  # any day in the last month; filter uses >= start

    agg = (
        Attendance.objects
        .filter(date__gte=start)
        .annotate(month=TruncMonth("date"))
        .values("month", "status")
        .annotate(total=Count("id"))
        .order_by("month", "status")
    )

    statuses = ["present", "absent", "late"]
    by_status = {s: {m: 0 for m in months} for s in statuses}

    for row in agg:
        m = row["month"].date() if hasattr(row["month"], "date") else row["month"]
        s = row["status"]
        if s in by_status and m in by_status[s]:
            by_status[s][m] = row["total"]

    labels = [m.strftime("%Y-%m") for m in months]
    present = [by_status["present"][m] for m in months]
    absent = [by_status["absent"][m] for m in months]
    late = [by_status["late"][m] for m in months]

    return JsonResponse({
        "labels": labels,
        "series": {"present": present, "absent": absent, "late": late},
    })
