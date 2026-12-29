# Security Design

How the Smart HR & Employee Management System protects its data.

## 1. Authentication
- Every page and API requires login, except the login page.
- Passwords are hashed by Django and never stored as plain text.
- Inactive and RESIGNED users cannot log in (is_active is false).

## 2. Authorization (role-based access)
| Role | Access |
|---|---|
| Admin | Users, roles, departments, full system view |
| HR | Employees, attendance corrections, leave approval, payroll |
| Employee | Own profile, own attendance, own leave, own payslips |

Rules:
1. Employees can never read another employee's attendance, leave or payroll.
2. Employees cannot approve or reject their own leave.
3. Payroll data is visible only to Admin, HR and the employee it belongs to.
4. The role is checked on the server for every request, not only hidden in the page.
5. The full matrix is in docs/role_permission_matrix.md.

## 3. Data protection
- Payslip files are served only through a checked download route, never as a public link.
- Employee records are never deleted; the status changes so history stays.
- Sensitive fields (salary, phone) are not shown in lists to roles that do not need them.

## 4. Secrets and configuration
- Passwords, keys and database settings live in a local .env file.
- The .env file is listed in .gitignore and is never committed.
- .env.example shows only the variable names, with no real values.
- The demo password is read from the DEMO_PASSWORD environment variable.

## 5. Audit and logging
- Every sensitive change (employee, attendance, leave, payroll) writes an audit log row with who, what and when.
- Every email is saved in the notification log as SENT or FAILED.
- Leave status changes are saved in the leave status history.

## 6. Input validation
- Forms and APIs validate dates, required fields and allowed status values.
- Business rules block invalid actions (for example, approving a leave that is not PENDING).
- Django protects against SQL injection (ORM), cross-site scripting (template escaping) and cross-site request forgery (CSRF tokens).

## 7. Repository safety
- The repository is public, so only fictional demo data is committed.
- No real names, emails, phone numbers, salaries or passwords are stored in the repo.
- Demo emails use the example.com domain.

## 8. Security tests (to automate with pytest)
| Test | Expected result |
|---|---|
| Open any page without login | Redirected to login |
| Employee opens another employee's profile | Access denied |
| Employee opens a payroll page | Access denied |
| Employee approves their own leave | Blocked |
| Employee downloads another employee's payslip | Blocked |
| Resigned user tries to log in | Login refused |
| HR approves a leave that is not PENDING | Blocked |

## 9. Known limitations
- Single company and single currency.
- No two-factor login in this version.
