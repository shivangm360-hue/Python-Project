
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('api/', include('employees.urls')),

    path('api/payroll/', include('payroll.urls')),

    path(
        'api/notifications/',
        include('hr_notifications.urls')
    ),

    path('api-auth/', include('rest_framework.urls')),
]
