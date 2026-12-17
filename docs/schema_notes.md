# Schema Notes (Draft v1)

These notes explain every table in docs/er_diagram.md: fields, keys, relationships and rules.
PK = primary key, FK = foreign key.

## 1. accounts app

### USER
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| username | string | unique |
| email | string | unique |
| password_hash | string | hashed by Django, never stored as plain text |
| role | string | ADMIN, HR or EMPLOYEE |
| is_active | bool | false = cannot log in |

### AUDIT_LOG
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| user_id | int | FK to USER (who did the action) |
| action | string | CREATE, UPDATE, DELETE, APPROVE, REJECT |
| table_name | string | table that was changed |
| record_id | int | id of the changed record |
| created_at | datetime | when it happened |

## 2. employees app

### DEPARTMENT
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| name | string | unique |
| description | string | optional |

### EMPLOYEE
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| user_id | int | FK to USER, one-to-one |
| department_id | int | FK to DEPARTMENT |
| employee_code | string | unique, e.g. EMP001 |
| full_name | string | required |
| job_title | string | required |
| employment_status | string | ACTIVE, ON_LEAVE or RESIGNED |
| joining_date | date | required |
| phone | string | optional |

## 3. attendance app

### ATTENDANCE
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| employee_id | int | FK to EMPLOYEE |
| date | date | one record per employee per day |
| check_in | datetime | |
| check_out | datetime | must be after check_in |
| status | string | PRESENT, ABSENT, HALF_DAY or ON_LEAVE |

## 4. leave_management app

### LEAVE_TYPE
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| name | string | CASUAL, SICK or EARNED |
| yearly_quota | int | days allowed per year |

### LEAVE_REQUEST
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| employee_id | int | FK to EMPLOYEE |
| leave_type_id | int | FK to LEAVE_TYPE |
| start_date | date | required |
| end_date | date | cannot be before start_date |
| reason | string | required |
| status | string | PENDING, APPROVED, REJECTED or CANCELLED |
| approver_note | string | remark from HR |

### LEAVE_STATUS_HISTORY
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| leave_request_id | int | FK to LEAVE_REQUEST |
| old_status | string | |
| new_status | string | |
| changed_by | int | FK to USER |
| changed_at | datetime | |

## 5. payroll app

### SALARY_COMPONENT
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| name | string | BASIC, HRA, BONUS, TAX |
| type | string | EARNING or DEDUCTION (Django field name: component_type) |

### EMPLOYEE_SALARY
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| employee_id | int | FK to EMPLOYEE |
| component_id | int | FK to SALARY_COMPONENT |
| amount | decimal | one row per employee per component |

### PAYROLL_PERIOD
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| month | int | 1 to 12 |
| year | int | |
| status | string | OPEN or CLOSED, unique per month and year |

### PAYROLL_RECORD
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| employee_id | int | FK to EMPLOYEE |
| period_id | int | FK to PAYROLL_PERIOD |
| gross_pay | decimal | sum of earnings |
| total_deductions | decimal | sum of deductions |
| net_pay | decimal | gross_pay minus total_deductions |
| payment_status | string | PENDING or PAID |

### PAYSLIP
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| payroll_record_id | int | FK to PAYROLL_RECORD, one-to-one |
| file_reference | string | storage path of the generated file |
| generated_at | datetime | |

### NOTIFICATION_LOG
| Field | Type | Notes |
|---|---|---|
| id | int | PK |
| user_id | int | FK to USER (receiver) |
| type | string | LEAVE_DECISION or PAYSLIP_READY |
| status | string | SENT or FAILED |
| sent_at | datetime | |

## 6. Relationships summary
- One USER has one EMPLOYEE profile.
- One DEPARTMENT has many EMPLOYEES.
- One EMPLOYEE has many ATTENDANCE records, LEAVE_REQUESTS, EMPLOYEE_SALARY rows and PAYROLL_RECORDS.
- One LEAVE_REQUEST has many LEAVE_STATUS_HISTORY rows.
- One PAYROLL_PERIOD has many PAYROLL_RECORDS.
- One PAYROLL_RECORD has one PAYSLIP.
- One USER has many NOTIFICATION_LOG and AUDIT_LOG rows.

## 7. Key business rules
1. Attendance: only one record per employee per date; check_out must be after check_in.
2. Leave: end_date cannot be before start_date; only a PENDING request can be approved, rejected or cancelled.
3. Every leave status change creates a LEAVE_STATUS_HISTORY row.
4. Payroll: only one payroll record per employee per period; no changes once the period is CLOSED.
5. net_pay = gross_pay - total_deductions.
6. An employee can only read their own attendance, leave and payslips.
7. Sensitive changes (employee, leave, attendance, payroll) write an AUDIT_LOG row.

## 8. Module ownership
| App | Owner |
|---|---|
| accounts, employees | Nissi |
| attendance, leave_management | Narendar |
| payroll, tests | Prasanth |
| reports, templates, static | Swanooj |
| config, docs, scripts | Renuka |
| repository setup | Shivang |
