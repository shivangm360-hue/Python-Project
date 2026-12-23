from rest_framework import status, viewsets
from rest_framework.decorators import action
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Payslip
from .serializers import PayslipGenerateSerializer, PayslipSerializer

PAYROLL_ROLES = {"ADMIN", "HR"}


def can_manage_payroll(user):
    return getattr(user, "role", None) in PAYROLL_ROLES


class PayslipViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = PayslipSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Payslip.objects.select_related(
            "payroll_record__employee", "payroll_record__period"
        ).order_by("-generated_at")
        if can_manage_payroll(self.request.user):
            return queryset
        return queryset.filter(payroll_record__employee=self.request.user)

    @action(detail=False, methods=["post"])
    def generate(self, request):
        if not can_manage_payroll(request.user):
            raise PermissionDenied("Only Admin or HR can generate payslips.")

        serializer = PayslipGenerateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        payslip, created = Payslip.objects.get_or_create(
            payroll_record=serializer.validated_data["payroll_record"]
        )
        return Response(
            PayslipSerializer(payslip).data,
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )
