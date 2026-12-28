"""Load the fictional demo data into the database.

Run from the repository root:
    python manage.py shell < scripts/seed_demo_data.py

Before running:
1. Set DEMO_PASSWORD in your local .env file (never commit it).
2. Check that the imports and field names below match the real models.
   See docs/seed_field_mapping.md.
"""
import os
import sys

from django.db import transaction

sys.path.insert(0, "scripts")

# Confirm these import paths with the real models.
from apps.accounts.models import User
from apps.attendance.models import Attendance
from apps.employees.models import Department, Employee
from apps.leave_management.models import LeaveRequest, LeaveType

from demo_attendance_leave import generate_attendance, generate_leave_requests
from demo_data import (
    DEPARTMENTS,
    LEAVE_TYPES,
    generate_employees,
    generate_users,
)


def clear_demo_data():
    """Remove old demo data so the script can be run again safely."""
    User.objects.filter(email__endswith="@example.com").delete()


def load_departments():
    for item in DEPARTMENTS:
        Department.objects.get_or_create(
            name=item["name"], defaults={"description": item["description"]}
        )


def load_leave_types():
    for item in LEAVE_TYPES:
        LeaveType.objects.get_or_create(
            name=item["name"], defaults={"yearly_quota": item["yearly_quota"]}
        )


def load_staff_users(password):
    for item in generate_users():
        User.objects.create_user(
            username=item["username"],
            email=item["email"],
            password=password,
            role=item["role"],
        )


def load_employees(password):
    by_code = {}
    for item in generate_employees():
        user = User.objects.create_user(
            username=item["username"],
            email=item["email"],
            password=password,
            role=item["role"],
        )
        employee = Employee.objects.create(
            user=user,
            department=Department.objects.get(name=item["department"]),
            employee_code=item["employee_code"],
            full_name=item["full_name"],
            job_title=item["job_title"],
            employment_status=item["employment_status"],
            joining_date=item["joining_date"],
            phone=item["phone"],
        )
        by_code[item["employee_code"]] = employee
    return by_code


def load_attendance(by_code):
    employees = generate_employees()
    for row in generate_attendance(employees):
        Attendance.objects.create(
            employee=by_code[row["employee_code"]],
            date=row["date"],
            check_in=row["check_in"],
            check_out=row["check_out"],
            status=row["status"],
        )


def load_leave_requests(by_code):
    employees = generate_employees()
    for row in generate_leave_requests(employees):
        LeaveRequest.objects.create(
            employee=by_code[row["employee_code"]],
            leave_type=LeaveType.objects.get(name=row["leave_type"]),
            start_date=row["start_date"],
            end_date=row["end_date"],
            reason=row["reason"],
            status=row["status"],
            approver_note=row["approver_note"],
        )


@transaction.atomic
def run():
    password = os.environ.get("DEMO_PASSWORD")
    if not password:
        raise SystemExit("Set the DEMO_PASSWORD environment variable first.")
    clear_demo_data()
    load_departments()
    load_leave_types()
    load_staff_users(password)
    by_code = load_employees(password)
    load_attendance(by_code)
    load_leave_requests(by_code)
    print("Demo data loaded.")


run()
