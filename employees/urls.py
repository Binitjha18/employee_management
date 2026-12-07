from django.urls import path
from .views import (
    DepartmentListCreateAPIView,
    DepartmentDetailAPIView,
    EmployeeListCreateAPIView,
    EmployeeDetailAPIView,
    UserRegistrationAPIView,
    UserProfileAPIView
)

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

urlpatterns = [
    path('departments/', DepartmentListCreateAPIView.as_view()),
    path('departments/<int:pk>/', DepartmentDetailAPIView.as_view()),

    # Employee APIs
    path('employees/', EmployeeListCreateAPIView.as_view()),
    path('employees/<int:pk>/', EmployeeDetailAPIView.as_view()),
    #Register and Login APIs
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),

    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/register/',UserRegistrationAPIView.as_view(),name='user_register'),
    
    #User Profile API
    path('auth/profile/',UserProfileAPIView.as_view(),name='user_profile'),
]