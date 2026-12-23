
from django.db import transaction
from django.http import FileResponse
from django.core.files.storage import default_storage

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import BasePermission
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError

from employees.models import User, Employee, AuditLog

from .models import (
    SalaryComponent,
    EmployeeSalary,
    PayrollPeriod,
    PayrollRecord,
    Payslip,
)

from .serializers import (
    SalaryComponentSerializer,
    EmployeeSalarySerializer,
    PayrollPeriodSerializer,
    PayrollRecordSerializer,
    PayslipSerializer,
)

from .permissions import IsPayslipOwnerOrStaff
from .services import generate_employee_payroll
from .payslip_service import generate_payslip


# Admin and HR Permission
class IsAdminOrHRNoDelete(BasePermission):

    def has_permission(self, request, view):
        user = request.user

        if not user or not user.is_authenticated:
            return False

        if user.role not in [User.Role.ADMIN, User.Role.HR]:
            return False

        if request.method == 'DELETE':
            return user.role == User.Role.ADMIN

        return True


# Salary Component API
class SalaryComponentViewSet(viewsets.ModelViewSet):

    queryset = SalaryComponent.objects.all()
    serializer_class = SalaryComponentSerializer
    permission_classes = [IsAdminOrHRNoDelete]


# Employee Salary API with Audit Logging
class EmployeeSalaryViewSet(viewsets.ModelViewSet):

    queryset = EmployeeSalary.objects.select_related(
        'employee', 'component'
    )

    serializer_class = EmployeeSalarySerializer
    permission_classes = [IsAdminOrHRNoDelete]

    def perform_create(self, serializer):

        with transaction.atomic():

            salary = serializer.save()

            AuditLog.objects.create(
                user=self.request.user,
                action='CREATE',
                entity='EmployeeSalary',
                record_id=salary.id,
                old_values=None,
                new_values={
                    'employee_id': salary.employee_id,
                    'component_id': salary.component_id,
                    'amount': str(salary.amount),
                }
            )

    def perform_update(self, serializer):

        with transaction.atomic():

            salary = serializer.instance

            old_values = {
                'employee_id': salary.employee_id,
                'component_id': salary.component_id,
                'amount': str(salary.amount),
            }

            salary = serializer.save()

            new_values = {
                'employee_id': salary.employee_id,
                'component_id': salary.component_id,
                'amount': str(salary.amount),
            }

            AuditLog.objects.create(
                user=self.request.user,
                action='UPDATE',
                entity='EmployeeSalary',
                record_id=salary.id,
                old_values=old_values,
                new_values=new_values
            )


# Payroll Period API
class PayrollPeriodViewSet(viewsets.ModelViewSet):

    queryset = PayrollPeriod.objects.all()
    serializer_class = PayrollPeriodSerializer
    permission_classes = [IsAdminOrHRNoDelete]

    @action(
        detail=True,
        methods=['post'],
        url_path='process'
    )
    def process_payroll(self, request, pk=None):

        period = self.get_object()

        if period.status != PayrollPeriod.Status.OPEN:
            return Response(
                {'error': 'This payroll period is already closed.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        employees = Employee.objects.all()

        if not employees.exists():
            return Response(
                {'error': 'No employees found.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        generated = []
        skipped = []

        for employee in employees:

            try:
                payroll_record = generate_employee_payroll(
                    employee=employee,
                    period=period
                )

                payslip = generate_payslip(payroll_record)

                generated.append({
                    'employee': employee.full_name,
                    'record_id': payroll_record.id,
                    'payslip_id': payslip.id,
                    'payslip_file': payslip.file_reference,
                    'gross_pay': str(payroll_record.gross_pay),
                    'total_deductions': str(
                        payroll_record.total_deductions
                    ),
                    'net_pay': str(payroll_record.net_pay),
                    'payment_status': payroll_record.payment_status,
                })

            except ValidationError as error:
                skipped.append({
                    'employee': employee.full_name,
                    'reason': str(error.detail),
                })

        return Response({
            'message': 'Monthly payroll processing completed.',
            'period': str(period),
            'generated_count': len(generated),
            'skipped_count': len(skipped),
            'generated_records': generated,
            'skipped_employees': skipped,
        }, status=status.HTTP_200_OK)


# Payroll Record API
class PayrollRecordViewSet(viewsets.ModelViewSet):

    queryset = PayrollRecord.objects.select_related(
        'employee', 'period'
    )

    serializer_class = PayrollRecordSerializer
    permission_classes = [IsAdminOrHRNoDelete]


# Payslip API
class PayslipViewSet(viewsets.ReadOnlyModelViewSet):

    serializer_class = PayslipSerializer
    permission_classes = [IsPayslipOwnerOrStaff]

    def get_queryset(self):

        user = self.request.user

        queryset = Payslip.objects.select_related(
            'payroll_record',
            'payroll_record__employee',
            'payroll_record__employee__user',
        )

        if user.role in [User.Role.ADMIN, User.Role.HR]:
            return queryset

        if user.role == User.Role.EMPLOYEE:

            if self.action == 'retrieve':
                return queryset

            return queryset.filter(
                payroll_record__employee__user=user
            )

        return queryset.none()

    @action(
        detail=True,
        methods=['get'],
        url_path='download'
    )
    def download(self, request, pk=None):

        payslip = self.get_object()

        if not payslip.file_reference:
            return Response(
                {'error': 'Payslip PDF is not available.'},
                status=status.HTTP_404_NOT_FOUND
            )

        if not default_storage.exists(payslip.file_reference):
            return Response(
                {'error': 'Payslip file not found.'},
                status=status.HTTP_404_NOT_FOUND
            )

        file = default_storage.open(
            payslip.file_reference,
            'rb'
        )

        filename = (
            f"payslip_"
            f"{payslip.payroll_record.employee.employee_code}_"
            f"{payslip.payroll_record.period.year}_"
            f"{payslip.payroll_record.period.month:02d}.pdf"
        )

        return FileResponse(
            file,
            as_attachment=True,
            filename=filename,
            content_type='application/pdf'
        )
