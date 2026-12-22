from decimal import Decimal

from rest_framework import serializers

from .models import EmployeeSalary, SalaryComponent


class SalaryComponentSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalaryComponent
        fields = "__all__"


class EmployeeSalarySerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeSalary
        fields = "__all__"

    def validate_amount(self, value):
        if value < Decimal("0"):
            raise serializers.ValidationError("Amount cannot be negative.")
        return value
