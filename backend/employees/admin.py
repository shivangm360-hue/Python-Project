
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Department, Employee, Attendance


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Employee Role', {'fields': ('role',)}),
    )

    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Employee Role', {'fields': ('role',)}),
    )


admin.site.register(Department)
admin.site.register(Employee)
admin.site.register(Attendance)
