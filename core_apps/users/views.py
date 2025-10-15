import logging
from typing import Optional
from django.conf import settings
from djoser.social.views import ProviderAuthView
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

logger = logging.getLogger(__name__)


def set_auth_cookies(response: Response, access_token: str, refresh_token: Optional[str] = None) -> None:
    """Helper function to securely set JWT tokens in cookies"""
    access_token_lifetime = settings.SIMPLE_JWT["ACCESS_TOKEN_LIFETIME"].total_seconds()
    cookie_settings = {
        "path": settings.COOKIE_PATH,
        "secure": settings.COOKIE_SECURE,
        "httponly": settings.COOKIE_HTTPONLY,
        "samesite": settings.COOKIE_SAMESITE,
        "max_age": access_token_lifetime,
    }
    response.set_cookie("access", access_token, **cookie_settings)

    if refresh_token:
        refresh_token_lifetime = settings.SIMPLE_JWT["REFRESH_TOKEN_LIFETIME"].total_seconds()
        refresh_settings = cookie_settings.copy()
        refresh_settings["max_age"] = refresh_token_lifetime
        response.set_cookie("refresh", refresh_token, **refresh_settings)

    logged_in_cookie_settings = cookie_settings.copy()
    logged_in_cookie_settings["httponly"] = False
    response.set_cookie("logged_in", True, **logged_in_cookie_settings)

    logger.info("✅ JWT cookies set successfully.")


class CustomTokenObtainPairView(TokenObtainPairView):
    """Custom JWT login view that returns tokens in cookies instead of response body."""

    def post(self, request, *args, **kwargs):
        token_res = super().post(request, *args, **kwargs)

        if token_res.status_code == status.HTTP_200_OK:
            access_token = token_res.data.get("access")
            refresh_token = token_res.data.get("refresh")

            if access_token and refresh_token:
                set_auth_cookies(token_res, access_token=access_token, refresh_token=refresh_token)
                token_res.data.pop("access", None)
                token_res.data.pop("refresh", None)
                token_res.data["message"] = "Login successful"
            else:
                token_res.data["message"] = "Tokens not found"
                logger.error("Access or refresh token missing in response data.")

        return token_res


class CustomTokenRefreshView(TokenRefreshView):
    def post(self, request, *args, **kwargs):
        refresh_token = request.COOKIES.get("refresh")

        if refresh_token:
            request.data["refresh"] = refresh_token
            refresh_res = super().post(request, *args, **kwargs)

            if refresh_res.status_code == status.HTTP_200_OK:
                access_token = refresh_res.data.get("access")
                refresh_token = refresh_res.data.get("refresh")

                if access_token and refresh_token:
                    set_auth_cookies(refresh_res, access_token, refresh_token)
                    refresh_res.data.pop("access", None)
                    refresh_res.data.pop("refresh", None)
                    refresh_res.data["message"] = "Access token refreshed"
                else:
                    refresh_res.data["message"] = "Token refresh failed"
                    logger.error("Access or refresh token missing in refresh response.")

            return refresh_res


class CustomProviderAuthView(ProviderAuthView):
    def post(self, request, *args, **kwargs):
        provider_res = super().post(request, *args, **kwargs)

        if provider_res.status_code == status.HTTP_200_OK:
            access_token = provider_res.data.get("access")
            refresh_token = provider_res.data.get("refresh")

            if access_token and refresh_token:
                set_auth_cookies(provider_res, access_token, refresh_token)
                provider_res.data.pop("access", None)
                provider_res.data.pop("refresh", None)
                provider_res.data["message"] = "Login successful via provider"
            else:
                provider_res.data["message"] = "Tokens missing in provider response"
                logger.error("Access or refresh token missing in provider login response.")

        return provider_res


class LogOutApiView(APIView):
    def post(self, request, *args, **kwargs):
        response = Response(status=status.HTTP_204_NO_CONTENT)
        response.delete_cookie("access")
        response.delete_cookie("refresh")
        response.delete_cookie("logged_in")
        return response
