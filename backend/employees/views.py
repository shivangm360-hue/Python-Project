
from django.db import transaction

from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import BasePermission, IsAuthenticated

from .models import (
    Attendance,
    Employee,
    Department,
    User,
    LeaveType,
    LeaveRequest,
    LeaveStatusHistory,
    AuditLog,
)

from .serializers import (
    AttendanceSerializer,
    EmployeeCreateSerializer,
    DepartmentSerializer,
    LeaveTypeSerializer,
    LeaveRequestSerializer,
    AuditLogSerializer,
)


# Automatic Audit Log Helper
def create_audit_log(
    user,
    action,
    entity,
    record_id,
    old_values=None,
    new_values=None
):
    AuditLog.objects.create(
        user=user,
        action=action,
        entity=entity,
        record_id=record_id,
        old_values=old_values,
        new_values=new_values,
    )


# HR and Admin Permission
class IsHRorAdmin(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role in [
                User.Role.ADMIN,
                User.Role.HR
            ]
        )


# HR Only Permission
class IsHROnly(BasePermission):
    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == User.Role.HR
        )


# Employee Creation API - HR and Admin Only
class EmployeeCreateAPIView(generics.CreateAPIView):
    queryset = Employee.objects.all()
    serializer_class = EmployeeCreateSerializer
    permission_classes = [IsHRorAdmin]

    @transaction.atomic
    def perform_create(self, serializer):
        employee = serializer.save()

        create_audit_log(
            user=self.request.user,
            action="CREATE",
            entity="Employee",
            record_id=employee.id,
            new_values={
                "employee_code": employee.employee_code,
                "full_name": employee.full_name,
                "job_title": employee.job_title,
                "employment_status": employee.employment_status,
                "department": employee.department.name,
            }
        )


# Department API - Authenticated Users
class DepartmentListAPIView(generics.ListAPIView):
    queryset = Department.objects.all().order_by('name')
    serializer_class = DepartmentSerializer
    permission_classes = [IsAuthenticated]


# Attendance List and Create API
class AttendanceListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        if user.role in [User.Role.ADMIN, User.Role.HR]:
            return Attendance.objects.all()

        return Attendance.objects.filter(
            employee__user=user
        )

    def create(self, request, *args, **kwargs):
        if request.user.role == User.Role.ADMIN:
            return Response(
                {"detail": "Admin cannot create attendance records."},
                status=status.HTTP_403_FORBIDDEN
            )

        return super().create(request, *args, **kwargs)

    @transaction.atomic
    def perform_create(self, serializer):
        user = self.request.user

        if user.role == User.Role.EMPLOYEE:
            attendance = serializer.save(
                employee=user.employee
            )
        else:
            attendance = serializer.save()

        create_audit_log(
            user=user,
            action="CREATE",
            entity="Attendance",
            record_id=attendance.id,
            new_values=AttendanceSerializer(attendance).data
        )


# Attendance Detail API
class AttendanceDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = AttendanceSerializer
    permission_classes = [IsAuthenticated]

    # DELETE is disabled
    http_method_names = [
        'get',
        'put',
        'patch',
        'head',
        'options'
    ]

    def get_queryset(self):
        user = self.request.user

        if user.role in [User.Role.ADMIN, User.Role.HR]:
            return Attendance.objects.all()

        return Attendance.objects.filter(
            employee__user=user
        )

    # Only HR can update attendance
    def update(self, request, *args, **kwargs):
        if request.user.role != User.Role.HR:
            return Response(
                {"detail": "Only HR can update attendance records."},
                status=status.HTTP_403_FORBIDDEN
            )

        return super().update(request, *args, **kwargs)

    @transaction.atomic
    def perform_update(self, serializer):
        old_values = AttendanceSerializer(
            serializer.instance
        ).data

        attendance = serializer.save()

        create_audit_log(
            user=self.request.user,
            action="UPDATE",
            entity="Attendance",
            record_id=attendance.id,
            old_values=old_values,
            new_values=AttendanceSerializer(attendance).data
        )


# Leave Type API
class LeaveTypeListAPIView(generics.ListAPIView):
    queryset = LeaveType.objects.all().order_by('name')
    serializer_class = LeaveTypeSerializer
    permission_classes = [IsAuthenticated]


# Leave Request List and Create API
class LeaveRequestListCreateAPIView(generics.ListCreateAPIView):
    serializer_class = LeaveRequestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user

        if user.role in [User.Role.ADMIN, User.Role.HR]:
            return LeaveRequest.objects.all().order_by('-id')

        return LeaveRequest.objects.filter(
            employee__user=user
        ).order_by('-id')

    @transaction.atomic
    def perform_create(self, serializer):
        leave_request = serializer.save(
            employee=self.request.user.employee
        )

        create_audit_log(
            user=self.request.user,
            action="CREATE",
            entity="LeaveRequest",
            record_id=leave_request.id,
            new_values=LeaveRequestSerializer(
                leave_request
            ).data
        )


# Leave Request Review API - HR Only
class LeaveRequestReviewAPIView(APIView):
    permission_classes = [IsHROnly]

    @transaction.atomic
    def patch(self, request, pk):
        try:
            leave_request = LeaveRequest.objects.select_for_update().get(
                pk=pk
            )
        except LeaveRequest.DoesNotExist:
            return Response(
                {"error": "Leave request not found."},
                status=status.HTTP_404_NOT_FOUND
            )

        new_status = request.data.get('status')
        approver_note = request.data.get('approver_note', '')

        allowed_statuses = [
            LeaveRequest.LeaveStatus.APPROVED,
            LeaveRequest.LeaveStatus.REJECTED
        ]

        if new_status not in allowed_statuses:
            return Response(
                {"error": "Status must be APPROVED or REJECTED."},
                status=status.HTTP_400_BAD_REQUEST
            )

        if leave_request.status != LeaveRequest.LeaveStatus.PENDING:
            return Response(
                {"error": "Only pending leave requests can be reviewed."},
                status=status.HTTP_400_BAD_REQUEST
            )

        old_values = LeaveRequestSerializer(leave_request).data
        old_status = leave_request.status

        leave_request.status = new_status
        leave_request.approver_note = approver_note

        leave_request.save(
            update_fields=['status', 'approver_note']
        )

        LeaveStatusHistory.objects.create(
            leave_request=leave_request,
            old_status=old_status,
            new_status=new_status,
            changed_by=request.user
        )

        new_values = LeaveRequestSerializer(leave_request).data

        create_audit_log(
            user=request.user,
            action="REVIEW",
            entity="LeaveRequest",
            record_id=leave_request.id,
            old_values=old_values,
            new_values=new_values
        )

        serializer = LeaveRequestSerializer(
            leave_request,
            context={'request': request}
        )

        return Response(
            {
                "message": "Leave request reviewed successfully.",
                "leave_request": serializer.data
            },
            status=status.HTTP_200_OK
        )


# Audit Log API - HR and Admin Only
class AuditLogListAPIView(generics.ListAPIView):
    queryset = AuditLog.objects.all().order_by('-timestamp')
    serializer_class = AuditLogSerializer
    permission_classes = [IsHRorAdmin]
