
from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    SalaryComponentViewSet,
    EmployeeSalaryViewSet,
    PayrollPeriodViewSet,
    PayrollRecordViewSet,
    PayslipViewSet,
)

router = DefaultRouter()

router.register(
    'salary-components',
    SalaryComponentViewSet,
    basename='salary-component'
)

router.register(
    'employee-salaries',
    EmployeeSalaryViewSet,
    basename='employee-salary'
)

router.register(
    'periods',
    PayrollPeriodViewSet,
    basename='payroll-period'
)

router.register(
    'records',
    PayrollRecordViewSet,
    basename='payroll-record'
)

router.register(
    'payslips',
    PayslipViewSet,
    basename='payslip'
)

urlpatterns = [
    path('', include(router.urls)),
]
