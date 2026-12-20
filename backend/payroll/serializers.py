
from rest_framework import serializers

from .models import (
    SalaryComponent,
    EmployeeSalary,
    PayrollPeriod,
    PayrollRecord,
    Payslip,
)


# Salary Component Serializer
class SalaryComponentSerializer(serializers.ModelSerializer):

    class Meta:
        model = SalaryComponent
        fields = [
            'id',
            'name',
            'component_type',
        ]
        read_only_fields = ['id']


# Employee Salary Serializer
class EmployeeSalarySerializer(serializers.ModelSerializer):

    class Meta:
        model = EmployeeSalary
        fields = [
            'id',
            'employee',
            'component',
            'amount',
        ]
        read_only_fields = ['id']


# Payroll Period Serializer
class PayrollPeriodSerializer(serializers.ModelSerializer):

    class Meta:
        model = PayrollPeriod
        fields = [
            'id',
            'month',
            'year',
            'status',
        ]
        read_only_fields = ['id']

    def validate_month(self, value):
        if value < 1 or value > 12:
            raise serializers.ValidationError(
                "Month must be between 1 and 12."
            )
        return value


# Payroll Record Serializer
class PayrollRecordSerializer(serializers.ModelSerializer):

    class Meta:
        model = PayrollRecord
        fields = [
            'id',
            'employee',
            'period',
            'gross_pay',
            'total_deductions',
            'net_pay',
            'payment_status',
            'created_at',
        ]
        read_only_fields = [
            'id',
            'created_at',
        ]


# Payslip Serializer
class PayslipSerializer(serializers.ModelSerializer):

    class Meta:
        model = Payslip
        fields = [
            'id',
            'payroll_record',
            'file_reference',
            'generated_at',
        ]
        read_only_fields = [
            'id',
            'generated_at',
        ]
