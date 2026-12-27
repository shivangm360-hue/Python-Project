from rest_framework import viewsets
from rest_framework.exceptions import ValidationError
from rest_framework.permissions import BasePermission

from .models import EmployeeSalary, SalaryComponent
from .serializers import EmployeeSalarySerializer, SalaryComponentSerializer


class IsAdminOrHR(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        if not (user and user.is_authenticated):
            return False
        role = str(getattr(user, "role", "")).upper()
        return user.is_superuser or role in {"ADMIN", "HR"}


class SalaryComponentViewSet(viewsets.ModelViewSet):
    queryset = SalaryComponent.objects.all().order_by("id")
    serializer_class = SalaryComponentSerializer
    permission_classes = [IsAdminOrHR]
    # No DELETE: set is_active to false to keep salary history
    http_method_names = ["get", "post", "put", "patch", "head", "options"]


class EmployeeSalaryViewSet(viewsets.ModelViewSet):
    serializer_class = EmployeeSalarySerializer
    permission_classes = [IsAdminOrHR]

    def get_queryset(self):
        queryset = EmployeeSalary.objects.select_related(
            "employee", "component"
        ).order_by("id")

        employee_id = self.request.query_params.get("employee")
        if employee_id:
            if not employee_id.isdecimal():
                raise ValidationError({"employee": "Must be a numeric ID."})
            queryset = queryset.filter(employee_id=employee_id)

        return queryset
