# Payroll Access Rules Plan

## Goal
Make sure payroll data is visible only to the people who should see it.
An Employee can view **only their own payslip**.

## Roles
| Role     | Description                          |
|----------|--------------------------------------|
| Admin    | Full control of the payroll module   |
| HR       | Manages payroll data for employees   |
| Employee | Read-only access to their own data   |

## Access Matrix
| Resource        | Admin             | HR                | Employee           |
|-----------------|-------------------|-------------------|--------------------|
| SalaryComponent | Create/Read/Edit/Delete | Create/Read/Edit | No access       |
| EmployeeSalary  | Create/Read/Edit/Delete | Create/Read/Edit | No access       |
| PayrollPeriod   | Create/Read/Edit/Delete | Create/Read/Edit | No access       |
| PayrollRecord   | Create/Read/Edit/Delete | Create/Read/Edit | No access       |
| Payslip         | Read all          | Read all          | Read **own only**  |

## Rules
1. Every payroll endpoint requires authentication.
2. Employee can fetch a payslip only if `payslip.employee == request.user`.
3. If an Employee requests another person's payslip, return `403 Forbidden`.
4. Employee has no create, edit or delete permission on any payroll model.
5. Only Admin can delete payroll data.
6. Unauthenticated requests return `401 Unauthorized`.

## Implementation Plan
1. Add custom permission classes in `apps/payroll/permissions.py`:
   `IsAdmin`, `IsHR`, `IsPayslipOwnerOrStaff`.
2. Filter the payslip queryset by role in the view's `get_queryset()`.
3. Apply the permission classes on every payroll view.

## Test Plan
- Employee can read their own payslip (200).
- Employee cannot read another employee's payslip (403).
- HR can read all payslips (200).
- Employee cannot create or edit payroll records (403).
- Anonymous user gets 401.
