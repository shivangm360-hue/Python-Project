from rest_framework.routers import SimpleRouter

from .payslip_api import PayslipViewSet

router = SimpleRouter()
router.register("payslips", PayslipViewSet, basename="payslip")

urlpatterns = router.urls
