# Role-Permission Matrix

Legend: C = Create, R = Read, U = Update, D = Delete, Own = only own records, - = no access

| Feature | Admin | HR | Employee |
|---|---|---|---|
| User accounts and roles | C R U D | R | Own (R, change password) |
| Departments | C R U D | C R U | R |
| Employee profiles | C R U D | C R U | Own (R, limited U) |
| Attendance records | R | C R U (corrections) | Own (C check-in/out, R) |
| Monthly attendance reports | R | R | Own (R) |
| Leave types | C R U D | R | R |
| Leave requests | R | R, Approve/Reject | Own (C, R, Cancel pending) |
| Salary components | C R U D | C R U | - |
| Payroll periods and records | R | C R U | - |
| Payslips | R | C R, Generate | Own (R, Download) |
| Email notification logs | R | R | - |
| Audit history | R | R (limited) | - |
| Dashboards | Admin dashboard | HR dashboard | Employee dashboard |
| Export (CSV/Excel/PDF) | All reports | HR reports | Own payslips and attendance |

## Access rules
1. Every protected page and API requires login.
2. Employees can never view another employee's profile, attendance, leave or payroll.
3. Payroll data is visible only to Admin, HR and the employee it belongs to.
4. Leave approval is done by HR only; employees cannot approve their own leave.
5. All sensitive changes (employee, leave, attendance, payroll) are written to audit history.
6. Permission rules must be covered by automated tests (access boundaries).
