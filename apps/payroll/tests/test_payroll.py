from datetime import date
from decimal import Decimal

from django.contrib.auth import get_user_model
from rest_framework import status
from rest_framework.test import APITestCase

from apps.employees.models import Employee
from apps.notifications.models import Notification
from apps.payroll.models import EmployeeSalary, Payslip, SalaryComponent
from apps.payroll.services import calculate_payroll

PAYSLIPS_URL = "/api/payroll/payslips/"


class PayrollTests(APITestCase):
    def setUp(self):
        self.hr = self.make_user("hr", "HR")
        self.user = self.make_user("emp1", "EMPLOYEE")
        other_user = self.make_user("emp2", "EMPLOYEE")

        self.employee = Employee.objects.create(user=self.user)
        self.other = Employee.objects.create(user=other_user)

        basic = SalaryComponent.objects.create(name="Basic", component_type="EARNING")
        tax = SalaryComponent.objects.create(name="Tax", component_type="DEDUCTION")

        for component, amount in ((basic, "50000.50"), (tax, "5000.25")):
            EmployeeSalary.objects.create(
                employee=self.employee,
                component=component,
                amount=Decimal(amount),
                effective_from=date(2026, 1, 1),
            )

    def make_user(self, username, role):
        return get_user_model().objects.create_user(
            username=username,
            email=f"{username}@example.com",
            password="test-pass-123",
            role=role,
        )

    def generate(self):
        return self.client.post(
            PAYSLIPS_URL, {"employee": self.employee.pk, "month": "2026-12-15"}
        )

    def test_calculation_uses_decimal(self):
        result = calculate_payroll(self.employee, date(2026, 12, 1))

        self.assertEqual(result["gross_earnings"], Decimal("50000.50"))
        self.assertEqual(result["total_deductions"], Decimal("5000.25"))
        self.assertEqual(result["net_salary"], Decimal("45000.25"))

    def test_hr_can_generate_payslip_and_notify(self):
        self.client.force_authenticate(self.hr)
        response = self.generate()

        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Payslip.objects.get().month, date(2026, 12, 1))
        self.assertTrue(Notification.objects.filter(recipient=self.user).exists())

    def test_duplicate_payslip_is_rejected(self):
        self.client.force_authenticate(self.hr)
        self.generate()
        response = self.generate()

        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(Payslip.objects.count(), 1)

    def test_employee_cannot_generate_payslip(self):
        self.client.force_authenticate(self.user)
        response = self.generate()

        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        self.assertFalse(Payslip.objects.exists())

    def test_employee_cannot_access_salary_apis(self):
        self.client.force_authenticate(self.user)

        for url in ("/api/payroll/components/", "/api/payroll/salaries/"):
            response = self.client.get(url)
            self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_employee_sees_only_own_payslips(self):
        for employee in (self.employee, self.other):
            Payslip.objects.create(
                employee=employee,
                month=date(2026, 12, 1),
                gross_earnings=Decimal("100.00"),
                total_deductions=Decimal("0.00"),
                net_salary=Decimal("100.00"),
            )
        self.client.force_authenticate(self.user)
        response = self.client.get(f"{PAYSLIPS_URL}me/")

        self.assertEqual(response.status_code, status.HTTP_200_OK)
        data = response.data
        rows = data["results"] if isinstance(data, dict) else data
        self.assertEqual([row["employee"] for row in rows], [self.employee.pk])
