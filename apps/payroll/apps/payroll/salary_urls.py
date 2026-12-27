from rest_framework.routers import DefaultRouter

from .views import EmployeeSalaryViewSet, SalaryComponentViewSet

router = DefaultRouter()
router.register("components", SalaryComponentViewSet, basename="salary-component")
router.register("employee-salaries", EmployeeSalaryViewSet, basename="employee-salary")

urlpatterns = router.urls
