from django.http import FileResponse, Http404
from django.core.files.storage import default_storage

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.permissions import BasePermission
from rest_framework.response import Response
from rest_framework.exceptions import ValidationError

from employees.models import User, Employee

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


# Admin and HR permissions
class IsAdminOrHRNoDelete(BasePermission):

    def has_permission(self, request, view):

        user = request.user

        if not user or not user.is_authenticated:
            return False

        if user.role not in [
            User.Role.ADMIN,
            User.Role.HR,
        ]:
            return False

        # Only Admin can delete
        if request.method == 'DELETE':
            return user.role == User.Role.ADMIN

        return True


# Salary Component Management
class SalaryComponentViewSet(viewsets.ModelViewSet):

    queryset = SalaryComponent.objects.all()

    serializer_class = SalaryComponentSerializer

    permission_classes = [IsAdminOrHRNoDelete]


# Employee Salary Management
class EmployeeSalaryViewSet(viewsets.ModelViewSet):

    queryset = EmployeeSalary.objects.select_related(
        'employee',
        'component'
    )

    serializer_class = EmployeeSalarySerializer

    permission_classes = [IsAdminOrHRNoDelete]


# Payroll Period Management
class PayrollPeriodViewSet(viewsets.ModelViewSet):

    queryset = PayrollPeriod.objects.all()

    serializer_class = PayrollPeriodSerializer

    permission_classes = [IsAdminOrHRNoDelete]

    # Monthly Payroll Processing
    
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
            f"payslip_{payslip.payroll_record.employee.employee_code}_"
            f"{payslip.payroll_record.period.year}_"
            f"{payslip.payroll_record.period.month:02d}.pdf"
        )

        return FileResponse(
            file,
            as_attachment=True,
            filename=filename,
            content_type='application/pdf'
        )


# Payroll Record Management
class PayrollRecordViewSet(viewsets.ModelViewSet):

    queryset = PayrollRecord.objects.select_related(
        'employee',
        'period'
    )

    serializer_class = PayrollRecordSerializer

    permission_classes = [IsAdminOrHRNoDelete]


# Payslip Management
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

        # Admin and HR can view all payslips
        if user.role in [
            User.Role.ADMIN,
            User.Role.HR,
        ]:

            return queryset

        # Employee can view only their own payslips
        if user.role == User.Role.EMPLOYEE:

            if self.action == 'retrieve':

                return queryset

            return queryset.filter(
                payroll_record__employee__user=user
            )

        return queryset.none()
