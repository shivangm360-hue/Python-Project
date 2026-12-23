# Seed Field Mapping

Maps the demo data fields in scripts/ to the database model fields.
Fill the "Model field" column once each model is pushed.

## Employees (scripts/demo_data.py)
| Demo data field | Model field | Status |
|---|---|---|
| username | User.username | to confirm |
| email | User.email | to confirm |
| role | User.role | to confirm (Nissi) |
| employee_code | Employee.employee_code | to confirm (Nissi) |
| full_name | Employee.full_name | to confirm (Nissi) |
| department | Employee.department | to confirm (Nissi) |
| job_title | Employee.job_title | to confirm (Nissi) |
| employment_status | Employee.employment_status | to confirm (Nissi) |
| joining_date | Employee.joining_date | to confirm (Nissi) |
| phone | Employee.phone | to confirm (Nissi) |

## Attendance and leave (scripts/demo_attendance_leave.py)
| Demo data field | Model field | Status |
|---|---|---|
| employee_code | Attendance.employee | to confirm (Narendar) |
| date | Attendance.date | to confirm (Narendar) |
| check_in, check_out | Attendance.check_in, check_out | to confirm (Narendar) |
| status | Attendance.status | to confirm (Narendar) |
| leave_type | LeaveRequest.leave_type | to confirm (Narendar) |
| start_date, end_date | LeaveRequest.start_date, end_date | to confirm (Narendar) |
| reason | LeaveRequest.reason | to confirm (Narendar) |
| status | LeaveRequest.status | to confirm (Narendar) |
| approver_note | LeaveRequest.approver_note | to confirm (Narendar) |

## Loader rules
1. Create departments and leave types first, then users and employees, then attendance and leave.
2. The demo password comes from the DEMO_PASSWORD environment variable.
3. The loader clears old demo data before loading, so it is safe to run again.
