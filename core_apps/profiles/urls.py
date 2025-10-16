from django.urls import path
from .views import (
    ProfileDetailAPIView,
    ProfileDetailAPIView,
    ProfileUpdateAPIView,
    AvatarUploadView,
    NonTenantProfileSerializer,
)

urlpatterns = [
    
    path('all/', ProfileDetailAPIView.as_view(), name='profile-list'),
    path('non-tenant-profiles/', NonTenantProfileSerializer.as_view(), name='non-tenant-profile-list'),
    path('details-page/', ProfileDetailAPIView.as_view(), name='profile-detail'),
    path('update-profiles/', ProfileUpdateAPIView.as_view(), name='profile-update'),
    path('upload-avatar/', AvatarUploadView.as_view(), name='profile-avatar'),
]
