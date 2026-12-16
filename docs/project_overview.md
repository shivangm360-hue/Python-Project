# Project Overview: Smart HR & Employee Management System

## The idea in one line
A web application that lets a company manage its employees, attendance, leave and salary in one place, instead of using Excel sheets, paper registers and WhatsApp messages.

## The problem it solves
- Employee details sit in spreadsheets.
- Attendance is marked on paper or in separate tools.
- Leave is requested over WhatsApp or email, so there is no record of who approved what.
- Payslips are made by hand, and anyone with the file can see everyone's salary.

This causes mistakes, lost records and privacy problems.

## Users
| User | What they do |
|---|---|
| Admin | Manages users, roles and departments, and has the full system view |
| HR | Manages employees, corrects attendance, approves or rejects leave, runs payroll |
| Employee | Views own profile, checks in and out, applies for leave, downloads own payslips |

Key rule: an employee can never see another employee's data, especially salary.

## Main flow
1. HR adds an employee to a department.
2. The employee logs in and checks in and out each day.
3. The employee applies for leave (status: Pending).
4. HR approves or rejects it with remarks, and the employee gets an email.
5. At month end, payroll runs from the salary components and a payslip is generated.
6. Dashboards show charts for headcount, departments, attendance and leave. Reports export as CSV, Excel or PDF.
7. Every sensitive change is recorded in an audit log.

## Key features and why they matter
| Feature | Why it matters |
|---|---|
| Role-based access | Each user sees only what they are allowed to see |
| Leave workflow with status history | Clear record of who requested, approved or rejected leave |
| Business rules | Stops wrong actions, e.g. only pending leave can be approved, end date cannot be before start date |
| Payroll and payslips | Replaces manual salary calculation |
| Email notifications | Employees are informed about decisions and payslips |
| Audit log | Every sensitive change is traceable |
| Dashboards and exports | Helps management make quick decisions |

## Technology stack
Django and Django REST Framework, PostgreSQL, HTML/CSS/JavaScript with Chart.js, pytest.

## One-line explanation
Our project is a Smart HR & Employee Management System that replaces spreadsheets by managing employees, attendance, leave approvals and payroll in one secure, role-based web application.
