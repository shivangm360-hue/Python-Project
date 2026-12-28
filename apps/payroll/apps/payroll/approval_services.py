from django.core.exceptions import ValidationError
from django.db import transaction

from .models import PayrollPeriod

DRAFT = "draft"
APPROVED = "approved"
PAID = "paid"


def _change_status(period_id, expected, new):
    """Move a payroll period to its next status while holding a row lock."""
    with transaction.atomic():
        period = PayrollPeriod.objects.select_for_update().get(pk=period_id)

        if period.status != expected:
            raise ValidationError(
                f"Cannot change status from '{period.status}' to '{new}'."
            )

        period.status = new
        period.save(update_fields=["status"])

    return period


def approve_payroll_period(period_id):
    return _change_status(period_id, DRAFT, APPROVED)


def mark_payroll_period_paid(period_id):
    return _change_status(period_id, APPROVED, PAID)


def ensure_period_editable(period_id):
    """
    Lock the period and reject changes unless it is still a draft.

    Call this inside the same transaction.atomic() block as the payroll edit.
    """
    period = PayrollPeriod.objects.select_for_update().get(pk=period_id)

    if period.status != DRAFT:
        raise ValidationError("Approved or paid payroll cannot be changed.")

    return period
