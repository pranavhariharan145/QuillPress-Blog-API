from django.urls import include, path
from rest_framework.routers import DefaultRouter
from .views import PostViewSet, current_user_view, login_view, logout_view

router = DefaultRouter()
router.register(r"posts", PostViewSet, basename="post")

urlpatterns = [
    path("", include(router.urls)),
    path("auth/me/", current_user_view, name="auth-me"),
    path("auth/login/", login_view, name="auth-login"),
    path("auth/logout/", logout_view, name="auth-logout"),
]