
from rest_framework.permissions import BasePermission, SAFE_METHODS

from employees.models import User


class IsAdmin(BasePermission):
    """Only Admin can access."""

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == User.Role.ADMIN
        )


class IsHR(BasePermission):
    """Only HR can access."""

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role == User.Role.HR
        )


class IsAdminOrHR(BasePermission):
    """Only Admin and HR can access."""

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
            and request.user.role in [
                User.Role.ADMIN,
                User.Role.HR,
            ]
        )


class IsPayslipOwnerOrStaff(BasePermission):
    """
    Admin and HR can view all payslips.
    Employees can view only their own payslips.
    """

    def has_permission(self, request, view):
        return (
            request.user
            and request.user.is_authenticated
        )

    def has_object_permission(self, request, view, obj):
        if request.user.role in [
            User.Role.ADMIN,
            User.Role.HR,
        ]:
            return request.method in SAFE_METHODS

        if request.user.role == User.Role.EMPLOYEE:
            return (
                request.method in SAFE_METHODS
                and obj.payroll_record.employee.user_id == request.user.id
            )

        return False
