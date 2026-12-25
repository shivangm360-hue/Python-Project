from rest_framework import serializers

from .models import Payslip


class PayslipSerializer(serializers.ModelSerializer):
    employee_name = serializers.StringRelatedField(source="employee", read_only=True)

    class Meta:
        model = Payslip
        fields = [
            "id", "employee", "employee_name", "month",
            "gross_earnings", "total_deductions", "net_salary", "created_at",
        ]
        read_only_fields = fields


class PayslipGenerateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payslip
        fields = ["employee", "month"]
        validators = []

    def validate(self, attrs):
        attrs["month"] = attrs["month"].replace(day=1)
        if Payslip.objects.filter(**attrs).exists():
            raise serializers.ValidationError(
                "A payslip already exists for this employee and month."
            )
        return attrs
