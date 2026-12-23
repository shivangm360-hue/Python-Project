from rest_framework import serializers

from .models import PayrollRecord, Payslip


class PayslipSerializer(serializers.ModelSerializer):
    employee = serializers.CharField(
        source="payroll_record.employee.get_username", read_only=True
    )
    period = serializers.CharField(source="payroll_record.period", read_only=True)
    gross_earnings = serializers.DecimalField(
        source="payroll_record.gross_earnings",
        max_digits=12, decimal_places=2, read_only=True,
    )
    total_deductions = serializers.DecimalField(
        source="payroll_record.total_deductions",
        max_digits=12, decimal_places=2, read_only=True,
    )
    net_pay = serializers.DecimalField(
        source="payroll_record.net_pay",
        max_digits=12, decimal_places=2, read_only=True,
    )

    class Meta:
        model = Payslip
        fields = [
            "id", "employee", "period", "gross_earnings",
            "total_deductions", "net_pay", "generated_at",
        ]


class PayslipGenerateSerializer(serializers.Serializer):
    payroll_record = serializers.PrimaryKeyRelatedField(
        queryset=PayrollRecord.objects.all()
    )
