# Demo Users

These accounts are created by the demo data scripts. All data is fictional.
The password is not written here or in code. It is read from the DEMO_PASSWORD environment variable.

| Role | Username | Email | What to show |
|---|---|---|---|
| Admin | admin_demo | admin@example.com | User, role and department management, full system view |
| HR | hr_demo1 | hr1@example.com | Add employees, approve or reject leave, payroll |
| HR | hr_demo2 | hr2@example.com | Second HR account for role checks |
| Employee | emp001 to emp020 | emp001@example.com to emp020@example.com | Check in and out, apply for leave, own payslips |

## Demo steps that use these accounts
1. Log in as hr_demo1 and add a new employee.
2. Log in as emp001, check in and apply for leave (status Pending).
3. Log in as hr_demo1 and approve the leave with a remark.
4. Log in as emp001 and try to open another employee's data: the system must block it.
5. Log in as admin_demo and show the dashboards.

## Setup
Set DEMO_PASSWORD in your local .env file before running the seed script. Never commit the .env file.
