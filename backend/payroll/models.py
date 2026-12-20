
from django.db import models


# Salary Component Model
class SalaryComponent(models.Model):

    class ComponentType(models.TextChoices):
        EARNING = 'EARNING', 'Earning'
        DEDUCTION = 'DEDUCTION', 'Deduction'

    name = models.CharField(
        max_length=50,
        unique=True
    )

    component_type = models.CharField(
        max_length=10,
        choices=ComponentType.choices
    )

    def __str__(self):
        return self.name


# Employee Salary Model
class EmployeeSalary(models.Model):

    employee = models.ForeignKey(
        'employees.Employee',
        on_delete=models.CASCADE,
        related_name='salary_components'
    )

    component = models.ForeignKey(
        SalaryComponent,
        on_delete=models.PROTECT
    )

    amount = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['employee', 'component'],
                name='unique_employee_salary_component'
            )
        ]

    def __str__(self):
        return f'{self.employee.full_name} - {self.component.name}'


# Payroll Period Model
class PayrollPeriod(models.Model):

    class PeriodStatus(models.TextChoices):
        OPEN = 'OPEN', 'Open'
        CLOSED = 'CLOSED', 'Closed'

    month = models.PositiveSmallIntegerField()
    year = models.PositiveIntegerField()

    status = models.CharField(
        max_length=10,
        choices=PeriodStatus.choices,
        default=PeriodStatus.OPEN
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['month', 'year'],
                name='unique_payroll_month_year'
            )
        ]

    def __str__(self):
        return f'{self.month}/{self.year}'


# Payroll Record Model
class PayrollRecord(models.Model):

    class PaymentStatus(models.TextChoices):
        PENDING = 'PENDING', 'Pending'
        PAID = 'PAID', 'Paid'

    employee = models.ForeignKey(
        'employees.Employee',
        on_delete=models.CASCADE,
        related_name='payroll_records'
    )

    period = models.ForeignKey(
        PayrollPeriod,
        on_delete=models.CASCADE,
        related_name='records'
    )

    gross_pay = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    total_deductions = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    net_pay = models.DecimalField(
        max_digits=12,
        decimal_places=2,
        default=0
    )

    payment_status = models.CharField(
        max_length=10,
        choices=PaymentStatus.choices
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['employee', 'period'],
                name='unique_employee_payroll_period'
            )
        ]

    def __str__(self):
        return f'{self.employee.full_name} - {self.period}'


# Payslip Model
class Payslip(models.Model):

    payroll_record = models.OneToOneField(
        PayrollRecord,
        on_delete=models.CASCADE
    )

    file_reference = models.CharField(
        max_length=255,
        blank=True
    )

    generated_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f'Payslip - {self.payroll_record}'
