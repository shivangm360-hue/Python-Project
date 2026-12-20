
from django.db import transaction
from rest_framework import serializers

from .models import (
    User,
    Employee,
    Department,
    Attendance,
    LeaveType,
    LeaveRequest,
    LeaveStatusHistory,
    AuditLog,
)


# Attendance Serializer
class AttendanceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Attendance
        fields = [
            'id',
            'employee',
            'date',
            'check_in',
            'check_out',
            'status',
        ]
        read_only_fields = ['id']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        request = self.context.get('request')

        if request and request.user.is_authenticated:
            if request.user.role == User.Role.EMPLOYEE:
                self.fields['employee'].read_only = True


# Department Serializer
class DepartmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Department
        fields = [
            'id',
            'name',
        ]


# Employee Create Serializer
class EmployeeCreateSerializer(serializers.ModelSerializer):

    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(
        write_only=True,
        min_length=8
    )
    role = serializers.ChoiceField(
        choices=User.Role.choices
    )
    department = serializers.PrimaryKeyRelatedField(
        queryset=Department.objects.all()
    )

    class Meta:
        model = Employee
        fields = [
            'username',
            'email',
            'password',
            'role',
            'full_name',
            'employee_code',
            'department',
            'job_title',
            'employment_status',
            'joining_date',
            'phone',
        ]

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError(
                "Username already exists."
            )
        return value

    def validate_employee_code(self, value):
        if Employee.objects.filter(
            employee_code=value
        ).exists():
            raise serializers.ValidationError(
                "Employee code already exists."
            )
        return value

    @transaction.atomic
    def create(self, validated_data):

        username = validated_data.pop('username')
        email = validated_data.pop('email')
        password = validated_data.pop('password')
        role = validated_data.pop('role')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=role
        )

        employee = Employee.objects.create(
            user=user,
            phone=validated_data.pop('phone', ''),
            **validated_data
        )

        return employee


# Leave Type Serializer
class LeaveTypeSerializer(serializers.ModelSerializer):

    class Meta:
        model = LeaveType
        fields = [
            'id',
            'name',
            'yearly_quota',
        ]


# Leave Request Serializer
class LeaveRequestSerializer(serializers.ModelSerializer):

    class Meta:
        model = LeaveRequest
        fields = [
            'id',
            'employee',
            'leave_type',
            'start_date',
            'end_date',
            'reason',
            'status',
            'approver_note',
        ]

        read_only_fields = [
            'id',
            'employee',
            'status',
            'approver_note',
        ]


# Leave Status History Serializer
class LeaveStatusHistorySerializer(serializers.ModelSerializer):

    class Meta:
        model = LeaveStatusHistory
        fields = [
            'id',
            'leave_request',
            'old_status',
            'new_status',
            'changed_by',
            'changed_at',
        ]

        read_only_fields = [
            'id',
            'changed_at',
        ]


# Audit Log Serializer
class AuditLogSerializer(serializers.ModelSerializer):

    class Meta:
        model = AuditLog
        fields = [
            'id',
            'user',
            'action',
            'entity',
            'record_id',
            'old_values',
            'new_values',
            'timestamp',
        ]

        read_only_fields = fields
