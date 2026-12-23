"""Synthetic demo data for the Smart HR & Employee Management System.

All values are fictional. No real personal data is used.
This module only builds Python data; a separate script loads it into the database.
"""
import random
from datetime import date, timedelta

random.seed(42)  # same data on every run

DEPARTMENTS = [
    {"name": "Engineering", "description": "Software development and IT"},
    {"name": "Human Resources", "description": "Hiring, payroll and employee support"},
    {"name": "Sales", "description": "Customer acquisition and accounts"},
    {"name": "Finance", "description": "Budgeting and accounting"},
    {"name": "Operations", "description": "Day-to-day business operations"},
]

LEAVE_TYPES = [
    {"name": "CASUAL", "yearly_quota": 12},
    {"name": "SICK", "yearly_quota": 10},
    {"name": "EARNED", "yearly_quota": 15},
]

SALARY_COMPONENTS = [
    {"name": "BASIC", "component_type": "EARNING"},
    {"name": "HRA", "component_type": "EARNING"},
    {"name": "BONUS", "component_type": "EARNING"},
    {"name": "TAX", "component_type": "DEDUCTION"},
    {"name": "PF", "component_type": "DEDUCTION"},
]

FIRST_NAMES = [
    "Aarav", "Diya", "Kabir", "Meera", "Rohan", "Sana", "Vikram", "Anika",
    "Arjun", "Isha", "Neel", "Priya", "Rahul", "Tara", "Varun", "Zoya",
    "Karan", "Nisha", "Dev", "Lata",
]

LAST_NAMES = [
    "Sharma", "Verma", "Reddy", "Nair", "Khan", "Das", "Patel", "Iyer",
    "Gupta", "Rao", "Singh", "Mehta", "Joshi", "Bose", "Menon", "Shah",
    "Kulkarni", "Pillai", "Chopra", "Malhotra",
]

JOB_TITLES = {
    "Engineering": ["Software Engineer", "QA Engineer", "DevOps Engineer"],
    "Human Resources": ["HR Executive", "Recruiter"],
    "Sales": ["Sales Executive", "Account Manager"],
    "Finance": ["Accountant", "Finance Analyst"],
    "Operations": ["Operations Associate", "Coordinator"],
}


def generate_users():
    """One Admin, two HR users. Employee users are created in generate_employees."""
    return [
        {"username": "admin_demo", "email": "admin@example.com", "role": "ADMIN"},
        {"username": "hr_demo1", "email": "hr1@example.com", "role": "HR"},
        {"username": "hr_demo2", "email": "hr2@example.com", "role": "HR"},
    ]


def generate_employees(count=20):
    """Return a list of fictional employees spread across departments."""
    employees = []
    for i in range(1, count + 1):
        department = DEPARTMENTS[(i - 1) % len(DEPARTMENTS)]["name"]
        first = FIRST_NAMES[(i - 1) % len(FIRST_NAMES)]
        last = LAST_NAMES[(i - 1) % len(LAST_NAMES)]
        joined = date(2024, 1, 1) + timedelta(days=random.randint(0, 600))
        employees.append(
            {
                "username": f"emp{i:03d}",
                "email": f"emp{i:03d}@example.com",
                "role": "EMPLOYEE",
                "employee_code": f"EMP{i:03d}",
                "full_name": f"{first} {last}",
                "department": department,
                "job_title": random.choice(JOB_TITLES[department]),
                "employment_status": "ACTIVE",
                "joining_date": joined,
                "phone": f"90000{i:05d}",
            }
        )
    return employees


if __name__ == "__main__":
    employees = generate_employees()
    print(f"Departments: {len(DEPARTMENTS)}")
    print(f"Employees: {len(employees)}")
    print(f"First employee: {employees[0]['employee_code']} {employees[0]['full_name']}")
