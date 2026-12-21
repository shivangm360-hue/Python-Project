# Seed Data Plan

Purpose: fill the database with synthetic demo data so every screen, report and test has data to show.
All data is fictional. No real names, emails, phone numbers or salaries are used.

## What will be created
| Data | Count | Notes |
|---|---|---|
| Users | 1 Admin, 2 HR, 20 Employees | Usernames like admin_demo, hr_demo1, emp001 |
| Departments | 5 | Engineering, Human Resources, Sales, Finance, Operations |
| Employees | 20 | Linked to users, spread across departments |
| Leave types | 3 | CASUAL, SICK, EARNED with yearly quotas |
| Leave requests | About 30 | Mix of PENDING, APPROVED, REJECTED, CANCELLED |
| Attendance | Last 30 days for every employee | Mostly PRESENT, a few ABSENT and HALF_DAY |
| Salary components | 5 | BASIC, HRA, BONUS (earnings), TAX, PF (deductions) |
| Payroll periods | 2 | One CLOSED (last month), one OPEN (this month) |
| Payroll records and payslips | For the closed period | net_pay = gross_pay - total_deductions |

## Rules
1. The same random seed is used, so the data is identical on every run.
2. Emails use the example.com domain.
3. The demo password is read from the environment variable DEMO_PASSWORD, never written in code.
4. The script can be run again safely: it clears old demo data first.
5. A Pending leave request is always included, ready for the approval demo.

## Files
- scripts/demo_data.py : generates the fictional data (no database needed)
- scripts/seed_demo_data.py : loads the data into the database (added after models are final)

## How to run (will be documented in README)
python manage.py shell < scripts/seed_demo_data.py
