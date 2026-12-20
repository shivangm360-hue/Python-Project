
from django.contrib import admin

from .models import (
    SalaryComponent,
    EmployeeSalary,
    PayrollPeriod,
    PayrollRecord,
    Payslip,
)


admin.site.register(SalaryComponent)
admin.site.register(EmployeeSalary)
admin.site.register(PayrollPeriod)
admin.site.register(PayrollRecord)
admin.site.register(Payslip)
