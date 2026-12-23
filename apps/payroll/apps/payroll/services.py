from decimal import ROUND_HALF_UP, Decimal

from .models import EmployeeSalary

TWO_PLACES = Decimal("0.01")


def calculate_payroll(employee):
    """Return total earnings, total deductions and net pay for an employee."""
    salaries = EmployeeSalary.objects.filter(
        employee=employee,
        component__is_active=True,
    ).select_related("component")

    earnings = Decimal("0.00")
    deductions = Decimal("0.00")

    for salary in salaries:
        component_type = salary.component.component_type

        if component_type == "EARNING":
            earnings += salary.amount
        elif component_type == "DEDUCTION":
            deductions += salary.amount
        else:
            raise ValueError(f"Unknown component type: {component_type}")

    net_pay = earnings - deductions

    if net_pay < 0:
        raise ValueError("Deductions cannot be greater than earnings.")

    return {
        "total_earnings": earnings.quantize(TWO_PLACES, rounding=ROUND_HALF_UP),
        "total_deductions": deductions.quantize(TWO_PLACES, rounding=ROUND_HALF_UP),
        "net_pay": net_pay.quantize(TWO_PLACES, rounding=ROUND_HALF_UP),
    }
