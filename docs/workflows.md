# Workflows and Business Rules

## 1. Leave request workflow

```mermaid
stateDiagram-v2
    [*] --> PENDING : Employee applies
    PENDING --> APPROVED : HR approves
    PENDING --> REJECTED : HR rejects
    PENDING --> CANCELLED : Employee cancels
    APPROVED --> [*]
    REJECTED --> [*]
    CANCELLED --> [*]
```

| From | To | Who can do it | Rule |
|---|---|---|---|
| (new) | PENDING | Employee | end_date cannot be before start_date |
| PENDING | APPROVED | HR | Remark is optional |
| PENDING | REJECTED | HR | Remark is required |
| PENDING | CANCELLED | Employee (own request) | Only while pending |

Rules:
1. Only a PENDING request can change status. APPROVED, REJECTED and CANCELLED are final.
2. An employee cannot approve or reject their own leave.
3. Every status change writes a LEAVE_STATUS_HISTORY row (old status, new status, changed by, time).
4. The employee gets an email when the request is approved or rejected.
5. Approved leave days are marked ON_LEAVE in attendance.

## 2. Employee status workflow

```mermaid
stateDiagram-v2
    [*] --> ACTIVE : HR creates employee
    ACTIVE --> ON_LEAVE : Approved leave starts
    ON_LEAVE --> ACTIVE : Leave ends
    ACTIVE --> RESIGNED : HR marks resigned
    RESIGNED --> [*]
```

Rules:
1. Only HR or Admin can create employees or change employment status.
2. A RESIGNED employee cannot log in (user is_active becomes false).
3. Employee records are never deleted; the status is changed so history stays.

## 3. Attendance rules
1. One attendance record per employee per date.
2. Check-in creates the record; check-out must be after check-in.
3. Status values: PRESENT, ABSENT, HALF_DAY, ON_LEAVE.
4. Employees can only check in and out for themselves, for today.
5. Corrections are done by HR only and are written to the audit log.
6. The monthly summary counts days per status for each employee.

## 4. Payroll workflow

```mermaid
stateDiagram-v2
    [*] --> OPEN : HR creates payroll period
    OPEN --> CLOSED : HR closes period
    CLOSED --> [*]
```

Steps:
1. HR creates a payroll period (month and year).
2. Salary components (earnings and deductions) are assigned to each employee.
3. Payroll runs: gross_pay = sum of earnings, total_deductions = sum of deductions, net_pay = gross_pay - total_deductions.
4. A payslip is generated for each payroll record.
5. The employee gets an email that the payslip is ready and can download only their own payslip.

Rules:
1. Only one payroll record per employee per period.
2. No changes are allowed after the period is CLOSED.
3. Only Admin, HR and the employee it belongs to can view payroll data.
4. Every payroll change writes an audit log row.

## 5. Notification workflow
1. Leave decision creates an email to the employee.
2. Payslip generation creates an email to the employee.
3. Each email is saved in NOTIFICATION_LOG as SENT or FAILED.
