
from django.db import transaction
from rest_framework import serializers
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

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


# 1. Employee Create Serializer
class EmployeeCreateSerializer(serializers.ModelSerializer):

    username = serializers.CharField(max_length=150)
    email = serializers.EmailField()
    password = serializers.CharField(
        write_only=True,
        min_length=8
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
            'full_name',
            'employee_code',
            'department',
            'job_title',
            'employment_status',
            'joining_date',
            'phone',
        ]

    def validate_username(self, value):
        value = value.strip()

        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError(
                "Username already exists."
            )

        return value

    def validate_email(self, value):
        value = value.strip()

        if User.objects.filter(email__iexact=value).exists():
            raise serializers.ValidationError(
                "Email address already exists."
            )

        return value

    def validate_employee_code(self, value):
        if Employee.objects.filter(employee_code=value).exists():
            raise serializers.ValidationError(
                "Employee code already exists."
            )

        return value

    @transaction.atomic
    def create(self, validated_data):
        username = validated_data.pop('username')
        email = validated_data.pop('email')
        password = validated_data.pop('password')

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password,
            role=User.Role.EMPLOYEE
        )

        employee = Employee.objects.create(
            user=user,
            **validated_data
        )

        return employee


# 2. Department Serializer
class DepartmentSerializer(serializers.ModelSerializer):

    class Meta:
        model = Department
        fields = '__all__'


# 3. Attendance Serializer
class AttendanceSerializer(serializers.ModelSerializer):

    class Meta:
        model = Attendance
        fields = '__all__'


# 4. Leave Type Serializer
class LeaveTypeSerializer(serializers.ModelSerializer):

    class Meta:
        model = LeaveType
        fields = '__all__'


# 5. Leave Request Serializer
class LeaveRequestSerializer(serializers.ModelSerializer):

    class Meta:
        model = LeaveRequest
        fields = '__all__'
        read_only_fields = ['status', 'approver_note']


# 6. Leave Status History Serializer
class LeaveStatusHistorySerializer(serializers.ModelSerializer):

    class Meta:
        model = LeaveStatusHistory
        fields = '__all__'
        read_only_fields = ['changed_at']


# 7. Audit Log Serializer
class AuditLogSerializer(serializers.ModelSerializer):

    class Meta:
        model = AuditLog
        fields = '__all__'
        read_only_fields = ['timestamp']
        # Custom JWT Login Serializer
class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):

    def validate(self, attrs):

        data = super().validate(attrs)

        user = self.user

        # Check employee account status
        if user.role == User.Role.EMPLOYEE:

            try:
                employee = user.employee

            except Employee.DoesNotExist:
                raise serializers.ValidationError(
                    "Employee profile not found."
                )

            if employee.employment_status == Employee.EmploymentStatus.RESIGNED:
                raise serializers.ValidationError(
                    "Your account is blocked because your employment status is Resigned."
                )

        return data