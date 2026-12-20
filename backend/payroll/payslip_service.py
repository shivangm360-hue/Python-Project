
from io import BytesIO
from decimal import Decimal

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)

from django.core.files.base import ContentFile
from django.core.files.storage import default_storage

from .models import Payslip, EmployeeSalary


def generate_payslip(payroll_record):

    # Check if payslip already exists
    payslip, created = Payslip.objects.get_or_create(
        payroll_record=payroll_record
    )

    if payslip.file_reference:
        return payslip

    employee = payroll_record.employee
    period = payroll_record.period

    salary_details = EmployeeSalary.objects.filter(
        employee=employee
    ).select_related('component')

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()
    content = []

    content.append(
        Paragraph("EMPLOYEE MONTHLY PAYSLIP", styles['Title'])
    )

    content.append(Spacer(1, 20))

    employee_data = [
        ["Employee Name", employee.full_name],
        ["Employee Code", employee.employee_code],
        ["Payroll Month", f"{period.month:02d}/{period.year}"],
        ["Payment Status", payroll_record.payment_status],
    ]

    employee_table = Table(employee_data, colWidths=[150, 300])

    employee_table.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('BACKGROUND', (0, 0), (0, -1), colors.lightgrey),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))

    content.append(employee_table)
    content.append(Spacer(1, 20))

    salary_data = [
        ["Salary Component", "Type", "Amount (INR)"]
    ]

    for item in salary_details:
        salary_data.append([
            item.component.name,
            item.component.component_type,
            str(item.amount),
        ])

    salary_data.extend([
        ["Gross Salary", "", str(payroll_record.gross_pay)],
        ["Total Deductions", "", str(payroll_record.total_deductions)],
        ["Net Salary", "", str(payroll_record.net_pay)],
    ])

    salary_table = Table(
        salary_data,
        colWidths=[200, 120, 130]
    )

    salary_table.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.5, colors.grey),
        ('BACKGROUND', (0, 0), (-1, 0), colors.lightblue),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('PADDING', (0, 0), (-1, -1), 8),
    ]))

    content.append(salary_table)

    document.build(content)

    pdf_content = buffer.getvalue()
    buffer.close()

    filename = (
        f"payslips/{employee.employee_code}_"
        f"{period.year}_{period.month:02d}.pdf"
    )

    saved_path = default_storage.save(
        filename,
        ContentFile(pdf_content)
    )

    payslip.file_reference = saved_path
    payslip.save(update_fields=['file_reference'])

    return payslip
