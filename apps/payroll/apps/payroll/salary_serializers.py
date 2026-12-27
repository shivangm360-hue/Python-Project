from decimal import Decimal

from rest_framework import serializers

from .models import EmployeeSalary, SalaryComponent


class SalaryComponentSerializer(serializers.ModelSerializer):
    class Meta:
        model = SalaryComponent
        fields = ["id", "name", "component_type", "is_active"]
        read_only_fields = ["id"]


class EmployeeSalarySerializer(serializers.ModelSerializer):
    component_name = serializers.CharField(source="component.name", read_only=True)
    amount = serializers.DecimalField(
        max_digits=12, decimal_places=2, min_value=Decimal("0.00")
    )

    class Meta:
        model = EmployeeSalary
        fields = [
            "id",
            "employee",
            "component",
            "component_name",
            "amount",
            "effective_from",
        ]
        read_only_fields = ["id"]

    def validate_component(self, component):
        if not component.is_active:
            raise serializers.ValidationError("This salary component is inactive.")
        return component
