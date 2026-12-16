from django.db import models


class SalaryComponent(models.Model):
    class ComponentType(models.TextChoices):
        EARNING = "EARNING", "Earning"
        DEDUCTION = "DEDUCTION", "Deduction"

    name = models.CharField(max_length=50, unique=True)
    component_type = models.CharField(max_length=10, choices=ComponentType.choices)

    def __str__(self):
        return f"{self.name} ({self.component_type})"


class EmployeeSalary(models.Model):
    employee = models.ForeignKey(
        "employees.Employee", on_delete=models.CASCADE, related_name="salary_components"
    )
    component = models.ForeignKey(SalaryComponent, on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=10, decimal_places=2)

    class Meta:
        unique_together = ("employee", "component")

    def __str__(self):
        return f"{self.employee} - {self.component.name}: {self.amount}"


class PayrollPeriod(models.Model):
    class Status(models.TextChoices):
        OPEN = "OPEN", "Open"
        CLOSED = "CLOSED", "Closed"

    month = models.PositiveSmallIntegerField()
    year = models.PositiveIntegerField()
    status = models.CharField(max_length=10, choices=Status.choices, default=Status.OPEN)

    class Meta:
        unique_together = ("month", "year")

    def __str__(self):
        return f"{self.month:02d}/{self.year} ({self.status})"


class PayrollRecord(models.Model):
    class PaymentStatus(models.TextChoices):
        PENDING = "PENDING", "Pending"
        PAID = "PAID", "Paid"

    employee = models.ForeignKey(
        "employees.Employee", on_delete=models.CASCADE, related_name="payroll_records"
    )
    period = models.ForeignKey(
        PayrollPeriod, on_delete=models.CASCADE, related_name="records"
    )
    gross_pay = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    total_deductions = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    net_pay = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    payment_status = models.CharField(
        max_length=10, choices=PaymentStatus.choices, default=PaymentStatus.PENDING
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("employee", "period")

    def __str__(self):
        return f"{self.employee} - {self.period}"


class Payslip(models.Model):
    payroll_record = models.OneToOneField(
        PayrollRecord, on_delete=models.CASCADE, related_name="payslip"
    )
    file_reference = models.CharField(max_length=255, blank=True)
    generated_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payslip: {self.payroll_record}"
