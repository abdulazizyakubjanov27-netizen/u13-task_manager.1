from django.urls import path
from rest_framework.routers import DefaultRouter

from accounts import views
from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenBlacklistView,
)

router = DefaultRouter()
router.register('auth', views.AuthViewSet, basename='auth')
router.register('auth-with-token', views.AuthWithTokenViewSet, basename='auth-toke')

urlpatterns = [
                  path('login_jwt/', TokenObtainPairView.as_view(), name='jwt_login'),
                  path('refresh/', TokenRefreshView.as_view(), name='refresh'),
                  path('logout_jwt/', TokenBlacklistView.as_view(), name='logout')
              ] + router.urls