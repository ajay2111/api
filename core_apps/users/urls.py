from django.urls import path, re_path
from .views import (
    CustomTokenObtainPairView,
    CustomTokenRefreshView,
    CustomProviderAuthView,
    LogOutApiView,
)

urlpatterns = [
    path('login/', CustomTokenObtainPairView.as_view(), name='create'),
    path('refresh/', CustomTokenRefreshView.as_view(), name='refresh'),
    path('logout/', LogOutApiView.as_view(), name='logout'),

    re_path(
        r'^o/(?P<provider>\S+)/$',
        CustomProviderAuthView.as_view(),
        name='provider=auth',
    ),
]
