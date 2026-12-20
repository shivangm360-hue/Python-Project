
from django.urls import path

from .views import (
    EmployeeCreateAPIView,
    DepartmentListAPIView,
    AttendanceListCreateAPIView,
    AttendanceDetailAPIView,
    LeaveTypeListAPIView,
    LeaveRequestListCreateAPIView,
    LeaveRequestReviewAPIView,
    AuditLogListAPIView,
)


urlpatterns = [
    # Employee API
    path(
        'employees/',
        EmployeeCreateAPIView.as_view(),
        name='employee-create'
    ),

    # Department API
    path(
        'departments/',
        DepartmentListAPIView.as_view(),
        name='department-list'
    ),

    # Attendance APIs
    path(
        'attendance/',
        AttendanceListCreateAPIView.as_view(),
        name='attendance-list-create'
    ),

    path(
        'attendance/<int:pk>/',
        AttendanceDetailAPIView.as_view(),
        name='attendance-detail'
    ),

    # Leave Type API
    path(
        'leave-types/',
        LeaveTypeListAPIView.as_view(),
        name='leave-type-list'
    ),

    # Leave Request APIs
    path(
        'leave-requests/',
        LeaveRequestListCreateAPIView.as_view(),
        name='leave-request-list-create'
    ),

    path(
        'leave-requests/<int:pk>/review/',
        LeaveRequestReviewAPIView.as_view(),
        name='leave-request-review'
    ),

    # Audit Log API
    path(
        'audit-logs/',
        AuditLogListAPIView.as_view(),
        name='audit-log-list'
    ),
]
