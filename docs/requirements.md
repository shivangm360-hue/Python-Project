# Requirements: Smart HR & Employee Management System

## 1. Overview
A web application that helps companies manage employees, attendance,
leave requests, departments and payroll records in one place, replacing
spreadsheets and separate systems.

## 2. User roles
- Admin: manages users, roles, departments and system settings
- HR: manages employees, attendance, leave approvals and payroll
- Employee: views own profile, marks attendance, applies for leave,
  views own payslips

## 3. Functional requirements
1. Secure login with role-based access (Admin, HR, Employee)
2. Employee registration, profile management and department assignment
3. Attendance check-in/check-out and monthly attendance summary
4. Leave application, approval/rejection with remarks and status history
5. Salary components, payroll periods and payslip generation/download
6. Email notifications for leave decisions and payslip availability
7. Dashboards with charts (headcount, departments, attendance, leave)
8. Search, filtering, pagination and CSV/Excel/PDF export
9. Audit history for sensitive employee, leave, attendance and payroll changes

## 4. Non-functional requirements
- Payroll and personal data visible to authorized roles only
- Secrets stored in environment variables (.env, never committed)
- Synthetic demo data only
- Automated tests for permissions and business rules

## 5. Technology stack
Python 3.11+, Django, Django REST Framework, PostgreSQL,
HTML/CSS/JavaScript, Chart.js, Celery and Redis (where useful), pytest

## 6. Assumptions
- Single company, one currency, monthly payroll cycle
- Leave types: casual, sick, earned (configurable)
- Leave states: Pending, Approved, Rejected, Cancelled
- Employee states: Active, On Leave, Resigned
