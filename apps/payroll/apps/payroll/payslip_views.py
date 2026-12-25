from django.db import IntegrityError, transaction
from rest_framework import mixins, permissions, serializers, status, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Payslip
from .serializers import PayslipGenerateSerializer, PayslipSerializer
from .services import calculate_payroll
from .views import IsAdminOrHR


class PayslipViewSet(mixins.CreateModelMixin, viewsets.ReadOnlyModelViewSet):
    queryset = Payslip.objects.select_related("employee").order_by("-month", "id")
    serializer_class = PayslipSerializer
    permission_classes = [IsAdminOrHR]

    def create(self, request, *args, **kwargs):
        serializer = PayslipGenerateSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        try:
            totals = calculate_payroll(data["employee"], data["month"])
            with transaction.atomic():
                payslip = Payslip.objects.create(**data, **totals)
        except ValueError as error:
            raise serializers.ValidationError({"detail": str(error)})
        except IntegrityError:
            raise serializers.ValidationError(
                {"detail": "Could not create the payslip. It may already exist."}
            )

        return Response(PayslipSerializer(payslip).data, status=status.HTTP_201_CREATED)

    @action(detail=False, methods=["get"], permission_classes=[permissions.IsAuthenticated])
    def me(self, request):
        queryset = self.get_queryset().filter(employee__user=request.user)
        page = self.paginate_queryset(queryset)
        if page is not None:
            return self.get_paginated_response(self.get_serializer(page, many=True).data)
        return Response(self.get_serializer(queryset, many=True).data)
