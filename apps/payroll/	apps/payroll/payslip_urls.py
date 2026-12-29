from django.urls import path

from .views import PayslipPDFView

urlpatterns = router.urls + [
    path("payslips/<int:pk>/pdf/", PayslipPDFView.as_view(), name="payslip-pdf"),
]
