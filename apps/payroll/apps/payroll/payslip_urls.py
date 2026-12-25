from rest_framework.routers import SimpleRouter

from .payslip_views import PayslipViewSet

router = SimpleRouter()
router.register("payslips", PayslipViewSet, basename="payslip")

urlpatterns = router.urls
