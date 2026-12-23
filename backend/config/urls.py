
from django.contrib import admin
from django.urls import path, include

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from employees.serializers import CustomTokenObtainPairSerializer


urlpatterns = [
    path('admin/', admin.site.urls),

    # Employee APIs
    path('api/', include('employees.urls')),

    # Payroll APIs
    path('api/payroll/', include('payroll.urls')),

    # Notification APIs
    path('api/notifications/', include('hr_notifications.urls')),

    # JWT Login with Employee Status Check
    path(
        'api/token/',
        TokenObtainPairView.as_view(
            serializer_class=CustomTokenObtainPairSerializer
        ),
        name='token_obtain_pair'
    ),

    # JWT Token Refresh
    path(
        'api/token/refresh/',
        TokenRefreshView.as_view(),
        name='token_refresh'
    ),

    # DRF Authentication
    path('api-auth/', include('rest_framework.urls')),
]
