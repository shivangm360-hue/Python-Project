import pytest
from django.urls import reverse

pytestmark = pytest.mark.django_db


# ---------- helpers ----------

@pytest.fixture
def payslip_of(employee_user):
    """Payslip owned by the Employee fixture user.
    Adjust the fields to match your Payslip model."""
    from apps.payroll.models import Payslip
    return Payslip.objects.create(employee=employee_user)


@pytest.fixture
def other_employee(django_user_model):
    return django_user_model.objects.create_user(
        username="other_employee",
        password="pass12345",
        role="EMPLOYEE",  # adjust to your role field
    )


@pytest.fixture
def other_payslip(other_employee):
    from apps.payroll.models import Payslip
    return Payslip.objects.create(employee=other_employee)


def detail_url(payslip):
    return reverse("payroll:payslip-detail", args=[payslip.pk])  # adjust URL name


# ---------- authentication ----------

def test_anonymous_user_cannot_view_payslip(client, payslip_of):
    response = client.get(detail_url(payslip_of))
    assert response.status_code in (301, 302, 401, 403)


# ---------- employee permissions ----------

def test_employee_can_view_own_payslip(client, employee_user, payslip_of):
    client.force_login(employee_user)
    response = client.get(detail_url(payslip_of))
    assert response.status_code == 200


def test_employee_cannot_view_other_payslip(client, employee_user, other_payslip):
    client.force_login(employee_user)
    response = client.get(detail_url(other_payslip))
    assert response.status_code in (403, 404)


# ---------- HR and Admin permissions ----------

def test_hr_can_view_any_payslip(client, hr_user, payslip_of):
    client.force_login(hr_user)
    response = client.get(detail_url(payslip_of))
    assert response.status_code == 200


def test_admin_can_view_any_payslip(client, admin_user, other_payslip):
    client.force_login(admin_user)
    response = client.get(detail_url(other_payslip))
    assert response.status_code == 200
