
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import (
    User,
    Department,
    Employee,
    Attendance,
    LeaveType,
    LeaveRequest,
    LeaveStatusHistory,
)


# Custom User Admin
@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Employee Role', {'fields': ('role',)}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Employee Role', {'fields': ('role',)}),
    )


# Department Admin
admin.site.register(Department)

# Employee Admin
admin.site.register(Employee)

# Attendance Admin
admin.site.register(Attendance)

# Leave Management Admin
admin.site.register(LeaveType)
admin.site.register(LeaveRequest)
admin.site.register(LeaveStatusHistory)
