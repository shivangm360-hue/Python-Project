import logging

from django.core.mail import send_mail
from django.db import transaction

logger = logging.getLogger(__name__)


def send_payslip_email(employee, period):
    """Email the employee after the payslip has been saved successfully."""
    user = getattr(employee, "user", None)
    email = getattr(employee, "email", "") or getattr(user, "email", "")

    if not email:
        logger.warning("No email address for employee %s", employee.pk)
        return

    def deliver():
        try:
            send_mail(
                subject="Your payslip is ready",
                message=(
                    f"Your payslip for {period} is ready.\n"
                    "Please log in to view it."
                ),
                from_email=None,  # uses DEFAULT_FROM_EMAIL
                recipient_list=[email],
            )
        except Exception:
            logger.exception("Payslip email failed for employee %s", employee.pk)

    transaction.on_commit(deliver)
