from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from .models import Payslip
from .pdf import build_payslip_pdf


class PayslipPDFView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request, pk):
        payslips = Payslip.objects.select_related("employee__user", "period")

        role = str(getattr(request.user, "role", "")).upper()
        if not (request.user.is_superuser or role in {"ADMIN", "HR"}):
            payslips = payslips.filter(
                employee__user=request.user,
                period__status__in=["approved", "paid"],
            )

        payslip = get_object_or_404(payslips, pk=pk)
        response = HttpResponse(
            build_payslip_pdf(payslip), content_type="application/pdf"
        )
        response["Content-Disposition"] = f'attachment; filename="payslip-{pk}.pdf"'
        return response
