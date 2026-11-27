from django.urls import path
from .views import ChangePasswordView, ProfileUpdateView, ProfileView, SignUpView

urlpatterns = [
    path("signup/", SignUpView.as_view(), name="signup"),
    path("profile/", ProfileView.as_view(), name="profile"),
    path("profile/edit/", ProfileUpdateView.as_view(), name="profile_edit"),
    path("profile/password/", ChangePasswordView.as_view(), name="change_password"),
]