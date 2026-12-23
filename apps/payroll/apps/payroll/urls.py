from .views import PayslipViewSet

router.register("payslips", PayslipViewSet, basename="payslip")
