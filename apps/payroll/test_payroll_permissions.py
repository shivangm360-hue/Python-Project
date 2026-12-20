import pytest
from django.urls import reverse

pytestmark = pytest.mark.django_db

PAYSLIP_LIST_URL = "/api/payroll/payslips/"


def payslip_detail_url(pk):
    return f"/api/payroll/payslips/{pk}/"


# ---------- Authentication ----------

def test_anonymous_user_cannot_list_payslips(api_client):
    response = api_client.get(PAYSLIP_LIST_URL)
    assert response.status_code in (401, 403)


def test_anonymous_user_cannot_view_payslip(api_client, payslip):
    response = api_client.get(payslip_detail_url(payslip.pk))
    assert response.status_code in (401, 403)


# ---------- Employee: own payslip only ----------

def test_employee_can_view_own_payslip(employee_client, employee_payslip):
    response = employee_client.get(payslip_detail_url(employee_payslip.pk))
    assert response.status_code == 200


def test_employee_cannot_view_other_employee_payslip(employee_client, other_payslip):
    response = employee_client.get(payslip_detail_url(other_payslip.pk))
    assert response.status_code in (403, 404)


def test_employee_list_contains_only_own_payslips(
    employee_client, employee_payslip, other_payslip
):
    response = employee_client.get(PAYSLIP_LIST_URL)
    assert response.status_code == 200
    ids = [item["id"] for item in response.json()]
    assert employee_payslip.pk in ids
    assert other_payslip.pk not in ids


def test_employee_cannot_create_payroll_record(employee_client):
    response = employee_client.post("/api/payroll/records/", {}, format="json")
    assert response.status_code == 403


# ---------- HR / Admin: full access ----------

def test_hr_can_view_any_payslip(hr_client, other_payslip):
    response = hr_client.get(payslip_detail_url(other_payslip.pk))
    assert response.status_code == 200


def test_admin_can_list_all_payslips(admin_client, employee_payslip, other_payslip):
    response = admin_client.get(PAYSLIP_LIST_URL)
    assert response.status_code == 200
    assert len(response.json()) >= 2
