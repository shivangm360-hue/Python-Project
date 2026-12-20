
from decimal import Decimal

from django.db import transaction
from rest_framework.exceptions import ValidationError

from .models import (
    EmployeeSalary,
    PayrollRecord,
    PayrollPeriod,
)


@transaction.atomic
def generate_employee_payroll(employee, period):

    # Check whether payroll period is open
    period = PayrollPeriod.objects.select_for_update().get(
        pk=period.pk
    )

    if period.status != PayrollPeriod.Status.OPEN:
        raise ValidationError(
            "Cannot process payroll for a closed period."
        )

    # Get employee salary components
    salary_details = EmployeeSalary.objects.filter(
        employee=employee
    ).select_related('component')

    if not salary_details.exists():
        raise ValidationError(
            "Salary details are not configured for this employee."
        )

    gross_pay = Decimal('0.00')
    total_deductions = Decimal('0.00')

    # Calculate earnings and deductions
    for salary in salary_details:

        if salary.amount < 0:
            raise ValidationError(
                "Salary component amount cannot be negative."
            )

        if salary.component.component_type == 'EARNING':
            gross_pay += salary.amount

        elif salary.component.component_type == 'DEDUCTION':
            total_deductions += salary.amount

    if gross_pay <= 0:
        raise ValidationError(
            "Employee must have at least one earning component."
        )

    if total_deductions > gross_pay:
        raise ValidationError(
            "Total deductions cannot exceed gross salary."
        )

    net_pay = gross_pay - total_deductions

    # Prevent duplicate payroll records
    existing_record = PayrollRecord.objects.filter(
        employee=employee,
        period=period
    ).first()

    if existing_record:
        raise ValidationError(
            "Payroll has already been generated for this employee and month."
        )

    # Save monthly payroll record
    payroll_record = PayrollRecord.objects.create(
        employee=employee,
        period=period,
        gross_pay=gross_pay,
        total_deductions=total_deductions,
        net_pay=net_pay,
        payment_status=PayrollRecord.PaymentStatus.PENDING
    )

    return payroll_record
