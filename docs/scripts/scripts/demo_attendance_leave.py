"""Synthetic attendance and leave data for the demo.

All values are fictional. This module only builds Python data; the loader
script (added after the models are final) saves it into the database.
Run from the repo root:  python scripts/demo_attendance_leave.py
"""
import random
from datetime import date, datetime, time, timedelta

from demo_data import LEAVE_TYPES, generate_employees

random.seed(7)  # same data on every run

REASONS = [
    "Family function",
    "Medical appointment",
    "Fever and rest",
    "Personal work",
    "Travel",
    "Festival holiday",
]


def generate_attendance(employees, days=30, today=None):
    """Weekday attendance for the last `days` days for every employee."""
    today = today or date.today()
    records = []
    for emp in employees:
        for offset in range(days, 0, -1):
            day = today - timedelta(days=offset)
            if day.weekday() >= 5:  # skip Saturday and Sunday
                continue
            roll = random.random()
            check_in = check_out = None
            if roll < 0.85:
                status = "PRESENT"
                check_in = datetime.combine(day, time(9, random.randint(0, 45)))
                check_out = datetime.combine(day, time(17, random.randint(30, 59)))
            elif roll < 0.92:
                status = "HALF_DAY"
                check_in = datetime.combine(day, time(9, random.randint(0, 30)))
                check_out = datetime.combine(day, time(13, random.randint(0, 30)))
            else:
                status = "ABSENT"
            records.append(
                {
                    "employee_code": emp["employee_code"],
                    "date": day,
                    "check_in": check_in,
                    "check_out": check_out,
                    "status": status,
                }
            )
    return records


def generate_leave_requests(employees, count=30, today=None):
    """Mixed-status leave requests. The first three are always PENDING."""
    today = today or date.today()
    requests = []
    for i in range(count):
        emp = random.choice(employees)
        leave_type = random.choice(LEAVE_TYPES)["name"]
        start = today + timedelta(days=random.randint(-20, 10))
        end = start + timedelta(days=random.randint(0, 2))
        if i < 3:
            status = "PENDING"  # ready for the approval demo
        else:
            status = random.choice(
                ["PENDING", "APPROVED", "APPROVED", "REJECTED", "CANCELLED"]
            )
        note = ""
        if status == "REJECTED":
            note = "Team is short staffed on these dates"
        elif status == "APPROVED":
            note = "Approved"
        requests.append(
            {
                "employee_code": emp["employee_code"],
                "leave_type": leave_type,
                "start_date": start,
                "end_date": end,
                "reason": random.choice(REASONS),
                "status": status,
                "approver_note": note,
            }
        )
    return requests


if __name__ == "__main__":
    employees = generate_employees()
    attendance = generate_attendance(employees)
    leaves = generate_leave_requests(employees)
    print(f"Attendance records: {len(attendance)}")
    print(f"Leave requests: {len(leaves)}")
    for status in ["PENDING", "APPROVED", "REJECTED", "CANCELLED"]:
        print(f"  {status}: {sum(1 for r in leaves if r['status'] == status)}")
