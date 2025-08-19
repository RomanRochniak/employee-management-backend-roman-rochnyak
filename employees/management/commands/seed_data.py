from django.core.management.base import BaseCommand
from django.utils import timezone
from faker import Faker
import random
from employees.models import Department, Employee
from attendance.models import Attendance
from performance.models import Performance

fake = Faker()

class Command(BaseCommand):
    help = "Seed database with departments, employees, attendance, performance"

    def add_arguments(self, parser):
        parser.add_argument("--employees", type=int, default=50, help="How many employees to create")
        parser.add_argument("--months", type=int, default=3, help="How many months of attendance to generate")
        parser.add_argument("--reset", action="store_true", help="Delete old data before seeding")

    def handle(self, *args, **options):
        n_employees = options["employees"]
        months = options["months"]
        reset = options["reset"]

        self.stdout.write(self.style.NOTICE("Seeding data..."))

        if reset:
            self.stdout.write("Deleting old data…")
            Attendance.objects.all().delete()
            Performance.objects.all().delete()
            Employee.objects.all().delete()
            Department.objects.all().delete()

        # Departments
        dept_names = ["Engineering", "HR", "Finance", "Marketing", "Sales", "Support"]
        departments = [Department.objects.get_or_create(name=n)[0] for n in dept_names]

        # Employees
        employees = []
        for _ in range(n_employees):
            dept = random.choice(departments)
            emp = Employee.objects.create(
                name=fake.name(),
                email=fake.unique.email(),
                phone=fake.phone_number()[:30],
                address=fake.address().replace("\n", ", "),
                date_joined=fake.date_between(start_date="-2y", end_date="today"),
                department=dept,
            )
            employees.append(emp)

        today = timezone.now().date()

        for emp in employees:
            # Performance: 3–5 entries
            for _ in range(random.randint(3, 5)):
                Performance.objects.create(
                    employee=emp,
                    rating=random.randint(1, 5),
                    review_date=fake.date_between(start_date="-1y", end_date=today),
                )

            # Attendance: unique dates
            target = months * 18  # ~ working days per month
            used_dates = set()
            attempts = 0
            while len(used_dates) < target and attempts < target * 3:
                attempts += 1
                rand_date = fake.date_between(start_date=f"-{months}m", end_date="today")
                if rand_date in used_dates:
                    continue
                used_dates.add(rand_date)
                status = random.choice([Attendance.PRESENT, Attendance.ABSENT, Attendance.LATE])
                # we guarantee uniqueness at the database level
                Attendance.objects.get_or_create(
                    employee=emp,
                    date=rand_date,
                    defaults={"status": status},
                )

        self.stdout.write(self.style.SUCCESS(f"Seeded {len(employees)} employees with attendance & performance."))
