from django.test import TestCase
from employees.models import User, Department, Employee
from payroll.models import (
    SalaryComponent,
    EmployeeSalary,
    PayrollPeriod,
    PayrollRecord,
    Payslip,
)


class PayrollModelTests(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username="test_employee",
            email="test@example.com",
            password="Test@123"
        )

        self.department = Department.objects.create(
            name="Testing"
        )

        self.employee = Employee.objects.create(
    user=self.user,
    employee_code="EMP100",
    full_name="Test Employee",
    job_title="Developer",
    joining_date="2026-01-01",
    department=self.department
)

    def test_salary_component_creation(self):
        component = SalaryComponent.objects.create(
            name="Basic Salary",
            component_type=SalaryComponent.ComponentType.EARNING
        )

        self.assertEqual(component.name, "Basic Salary")

    def test_employee_salary_creation(self):
        component = SalaryComponent.objects.create(
            name="Basic Salary",
            component_type=SalaryComponent.ComponentType.EARNING
        )

        salary = EmployeeSalary.objects.create(
            employee=self.employee,
            component=component,
            amount=25000
        )

        self.assertEqual(salary.amount, 25000)

    def test_payroll_period_creation(self):
        period = PayrollPeriod.objects.create(
            month=12,
            year=2026
        )

        self.assertEqual(period.status, PayrollPeriod.PeriodStatus.OPEN)

    def test_payroll_record_creation(self):
        period = PayrollPeriod.objects.create(
            month=12,
            year=2026
        )

        record = PayrollRecord.objects.create(
            employee=self.employee,
            period=period,
            gross_pay=25000,
            total_deductions=2000,
            net_pay=23000,
            payment_status=PayrollRecord.PaymentStatus.PENDING
        )

        self.assertEqual(record.net_pay, 23000)

    def test_payslip_creation(self):
        period = PayrollPeriod.objects.create(
            month=12,
            year=2026
        )

        record = PayrollRecord.objects.create(
            employee=self.employee,
            period=period,
            gross_pay=25000,
            total_deductions=2000,
            net_pay=23000,
            payment_status=PayrollRecord.PaymentStatus.PENDING
        )

        payslip = Payslip.objects.create(
            payroll_record=record
        )

        self.assertEqual(payslip.payroll_record, record)