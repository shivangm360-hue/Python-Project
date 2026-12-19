# Demo Flow

The demo shows the project working from start to finish as one story. Target time: 10 to 12 minutes.

## Story
HR adds an employee, the employee checks in and applies for leave, HR approves it, payroll runs, the payslip is generated and the dashboard updates.

## Part 1: Introduction (2 min) - Renuka
- The problem: HR work is scattered across Excel, paper registers and WhatsApp.
- The solution: one web app for employees, attendance, leave and payroll.
- The three users: Admin, HR and Employee.
- Show docs/er_diagram.md and docs/role_permission_matrix.md.

## Part 2: Login and employee management (2 min) - Nissi
- Log in as Admin, HR and Employee, and show that each sees a different dashboard.
- As HR, add a department and a new employee.
- Show search and filters on the employee list.

## Part 3: Attendance and leave (2 min) - Narendar
- As the Employee, check in and check out.
- Open the monthly attendance summary.
- Apply for leave (status: Pending).
- As HR, approve the leave with a remark (status: Approved).
- Show the leave status history.
- Try an invalid action, such as approving an already rejected leave, and show that the system blocks it.

## Part 4: Payroll and security (2 min) - Prasanth
- Show salary components and a payroll period.
- Generate a payslip and download it.
- Show the email notification for the leave decision.
- Show the audit log entries.
- Show that an Employee cannot open another employee's data or any payroll page.
- Run the pytest permission tests and show them passing.

## Part 5: Dashboards and reports (2 min) - Swanooj
- Charts for headcount, departments, attendance and leave.
- A form validation error, for example a wrong date range.
- Export a report as CSV, Excel and PDF.

## Part 6: GitHub (1 min) - Shivang
- Commit history from all members.
- Branches, README and setup guide.

## Part 7: Conclusion (1 min) - Renuka
- What the project achieved.
- Limitations: single company, single currency.
- Future improvements: mobile app, biometric attendance, tax reports.
- Questions and answers.

## Before the demo
- Seed data ready: one Admin, one HR and one Employee user, so every screen has data.
- A leave request in Pending status, ready to approve.
- One sample payslip.
- A backup screen recording of the full flow, in case something fails live.
- Two rehearsals, and code frozen one day before the demo.

## Rules for a smooth demo
- Use synthetic data only, never real employee data.
- One person drives the screen, and the others explain their own part.
- Each person answers questions about their own module.
