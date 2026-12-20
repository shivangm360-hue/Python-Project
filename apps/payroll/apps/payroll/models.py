from decimal import Decimal
from django.conf import settings
from django.db import models


class SalaryComponent(models.Model):
    EARNING = "earning"
    DEDUCTION = "deduction"
    TYPE_CHOICES = [(EARNING, "Earning"), (DEDUCTION, "Deduction")]

    name = models.CharField(max_length=100, unique=True)
    component_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    is_taxable = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} ({self.component_type})"


class EmployeeSalary(models.Model):
    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="salaries"
    )
    component = models.ForeignKey(SalaryComponent, on_delete=models.PROTECT)
    amount = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal("0.00"))
    effective_from = models.DateField()

    class Meta:
        unique_together = ("employee", "component", "effective_from")

    def __str__(self):
        return f"{self.employee} - {self.component.name}: {self.amount}"


class PayrollPeriod(models.Model):
    start_date = models.DateField()
    end_date = models.DateField()
    is_closed = models.BooleanField(default=False)

    class Meta:
        unique_together = ("start_date", "end_date")
        ordering = ["-start_date"]

    def __str__(self):
        return f"{self.start_date} to {self.end_date}"


class PayrollRecord(models.Model):
    employee = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="payroll_records"
    )
    period = models.ForeignKey(
        PayrollPeriod, on_delete=models.CASCADE, related_name="records"
    )
    gross_pay = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal("0.00"))
    total_deductions = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal("0.00"))
    net_pay = models.DecimalField(max_digits=12, decimal_places=2, default=Decimal("0.00"))
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("employee", "period")

    def __str__(self):
        return f"{self.employee} - {self.period}"


class Payslip(models.Model):
    record = models.OneToOneField(
        PayrollRecord, on_delete=models.CASCADE, related_name="payslip"
    )
    generated_at = models.DateTimeField(auto_now_add=True)
    pdf_file = models.FileField(upload_to="payslips/", blank=True, null=True)

    def __str__(self):
        return f"Payslip for {self.record}"
