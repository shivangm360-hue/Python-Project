from .models import Notification


def notify_payslip_generated(payslip):
    """Notify the employee that a new payslip is available."""
    return Notification.objects.create(
        recipient=payslip.employee.user,
        title="Payslip generated",
        message=f"Your payslip for {payslip.month:%B %Y} is now available.",
    )
