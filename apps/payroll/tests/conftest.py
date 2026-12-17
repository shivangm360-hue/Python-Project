import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

User = get_user_model()


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def admin_user(db):
    return User.objects.create_user(
        username="admin_user",
        email="admin@example.com",
        password="Admin@123",
        role="ADMIN",
        is_staff=True,
    )


@pytest.fixture
def hr_user(db):
    return User.objects.create_user(
        username="hr_user",
        email="hr@example.com",
        password="Hr@12345",
        role="HR",
    )


@pytest.fixture
def employee_user(db):
    return User.objects.create_user(
        username="employee_user",
        email="employee@example.com",
        password="Emp@12345",
        role="EMPLOYEE",
    )


@pytest.fixture
def admin_client(api_client, admin_user):
    api_client.force_authenticate(user=admin_user)
    return api_client


@pytest.fixture
def hr_client(api_client, hr_user):
    api_client.force_authenticate(user=hr_user)
    return api_client


@pytest.fixture
def employee_client(api_client, employee_user):
    api_client.force_authenticate(user=employee_user)
    return api_client
