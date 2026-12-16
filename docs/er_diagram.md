# ER Diagram (Draft v1)

```mermaid
erDiagram
    USER ||--o| EMPLOYEE : "has profile"
    DEPARTMENT ||--o{ EMPLOYEE : "has"
    EMPLOYEE ||--o{ ATTENDANCE : "records"
    EMPLOYEE ||--o{ LEAVE_REQUEST : "applies"
    LEAVE_TYPE ||--o{ LEAVE_REQUEST : "categorizes"
    LEAVE_REQUEST ||--o{ LEAVE_STATUS_HISTORY : "tracks"
    USER ||--o{ LEAVE_STATUS_HISTORY : "changed by"
    EMPLOYEE ||--o{ EMPLOYEE_SALARY : "has"
    SALARY_COMPONENT ||--o{ EMPLOYEE_SALARY : "defines"
    PAYROLL_PERIOD ||--o{ PAYROLL_RECORD : "contains"
    EMPLOYEE ||--o{ PAYROLL_RECORD : "paid via"
    PAYROLL_RECORD ||--o| PAYSLIP : "generates"
    USER ||--o{ NOTIFICATION_LOG : "receives"
    USER ||--o{ AUDIT_LOG : "performs"

    USER {
        int id PK
        string username
        string email
        string password_hash
        string role "ADMIN, HR, EMPLOYEE"
        bool is_active
    }
    DEPARTMENT {
        int id PK
        string name
        string description
    }
    EMPLOYEE {
        int id PK
        int user_id FK
        int department_id FK
        string employee_code
        string full_name
        string job_title
        string employment_status "ACTIVE, ON_LEAVE, RESIGNED"
        date joining_date
        string phone
    }
    ATTENDANCE {
        int id PK
        int employee_id FK
        date date
        datetime check_in
        datetime check_out
        string status "PRESENT, ABSENT, HALF_DAY, ON_LEAVE"
    }
    LEAVE_TYPE {
        int id PK
        string name "CASUAL, SICK, EARNED"
        int yearly_quota
    }
    LEAVE_REQUEST {
        int id PK
        int employee_id FK
        int leave_type_id FK
        date start_date
        date end_date
        string reason
        string status "PENDING, APPROVED, REJECTED, CANCELLED"
        string approver_note
    }
    LEAVE_STATUS_HISTORY {
        int id PK
        int leave_request_id FK
        string old_status
        string new_status
        int changed_by FK
        datetime changed_at
    }
    SALARY_COMPONENT {
        int id PK
        string name "BASIC, HRA, BONUS, TAX"
        string type "EARNING, DEDUCTION"
    }
    EMPLOYEE_SALARY {
        int id PK
        int employee_id FK
        int component_id FK
        decimal amount
    }
    PAYROLL_PERIOD {
        int id PK
        int month
        int year
        string status "OPEN, CLOSED"
    }
    PAYROLL_RECORD {
        int id PK
        int employee_id FK
        int period_id FK
        decimal gross_pay
        decimal total_deductions
        decimal net_pay
        string payment_status "PENDING, PAID"
    }
    PAYSLIP {
        int id PK
        int payroll_record_id FK
        string file_reference
        datetime generated_at
    }
    NOTIFICATION_LOG {
        int id PK
        int user_id FK
        string type "LEAVE_DECISION, PAYSLIP_READY"
        string status "SENT, FAILED"
        datetime sent_at
    }
    AUDIT_LOG {
        int id PK
        int user_id FK
        string action
        string table_name
        int record_id
        datetime created_at
    }
```
