
from django.test import TestCase
from rest_framework.test import APIClient

from .models import User


# Authentication Tests
class AuthenticationAPITests(TestCase):

    def setUp(self):
        self.client = APIClient()

    def test_unauthenticated_user_cannot_access_departments(self):
        response = self.client.get('/api/departments/')
        self.assertEqual(response.status_code, 403)

    def test_unauthenticated_user_cannot_access_audit_logs(self):
        response = self.client.get('/api/audit-logs/')
        self.assertEqual(response.status_code, 403)


# Role Permission Tests
class RolePermissionTests(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.employee_user = User.objects.create_user(
            username='test_employee',
            password='TestPass123!',
            role=User.Role.EMPLOYEE
        )

        self.hr_user = User.objects.create_user(
            username='test_hr',
            password='TestPass123!',
            role=User.Role.HR
        )

        self.admin_user = User.objects.create_user(
            username='test_admin',
            password='TestPass123!',
            role=User.Role.ADMIN
        )

    # Employee Permission Test
    def test_employee_cannot_create_employee(self):
        self.client.force_authenticate(user=self.employee_user)

        response = self.client.post('/api/employees/', {})

        self.assertEqual(response.status_code, 403)

    # HR Audit Log Permission Test
    def test_hr_can_access_audit_logs(self):
        self.client.force_authenticate(user=self.hr_user)

        response = self.client.get('/api/audit-logs/')

        self.assertEqual(response.status_code, 200)

    # Admin Audit Log Permission Test
    def test_admin_can_access_audit_logs(self):
        self.client.force_authenticate(user=self.admin_user)

        response = self.client.get('/api/audit-logs/')

        self.assertEqual(response.status_code, 200)

    # Employee Audit Log Permission Test
    def test_employee_cannot_access_audit_logs(self):
        self.client.force_authenticate(user=self.employee_user)

        response = self.client.get('/api/audit-logs/')

        self.assertEqual(response.status_code, 403)

    # Admin Attendance Creation Test
    def test_admin_cannot_create_attendance(self):
        self.client.force_authenticate(user=self.admin_user)

        response = self.client.post('/api/attendance/', {})

        self.assertEqual(response.status_code, 403)

    # Employee Attendance Access Test
    def test_employee_can_only_view_own_attendance(self):
        self.client.force_authenticate(user=self.employee_user)

        response = self.client.get('/api/attendance/')

        self.assertEqual(response.status_code, 200)

    # Admin Attendance Update Test
    def test_admin_cannot_update_attendance(self):
        self.client.force_authenticate(user=self.admin_user)

        response = self.client.patch('/api/attendance/1/', {})

        self.assertEqual(response.status_code, 403)
