from django.urls import path, include

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from .views import home_overview, register_user, login_user, LoginUserView

urlpatterns = [
    path("", home_overview, name="home"),
    
    # prebuilt class views
    # path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    # path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
    
    # Function based auth
    path("api/login/", login_user, name="login_user"),
    path("api/register/", register_user, name="register_user"),
    
    # Class based auth
    path("api/auth/login/", LoginUserView.as_view(), name="login_user_view"),
]
