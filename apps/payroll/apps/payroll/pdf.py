from io import BytesIO

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas


def build_payslip_pdf(payslip):
    """Return the payslip as PDF bytes."""
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    _, height = A4

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(50, height - 60, "Payslip")

    user = payslip.employee.user
    rows = [
        ("Employee", user.get_full_name() or user.get_username()),
        ("Period", str(payslip.period)),
        ("Gross earnings", f"INR {payslip.gross_earnings:,.2f}"),
        ("Total deductions", f"INR {payslip.total_deductions:,.2f}"),
        ("Net pay", f"INR {payslip.net_pay:,.2f}"),
    ]

    pdf.setFont("Helvetica", 11)
    y = height - 100
    for label, value in rows:
        pdf.drawString(50, y, label)
        pdf.drawString(200, y, value)
        y -= 22

    pdf.showPage()
    pdf.save()
    return buffer.getvalue()
