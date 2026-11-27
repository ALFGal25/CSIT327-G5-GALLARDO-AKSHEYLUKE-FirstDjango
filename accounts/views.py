from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.views import LoginView, PasswordChangeView
from django.contrib.messages.views import SuccessMessageMixin
from django.urls import reverse_lazy
from django.views.generic import CreateView, TemplateView, UpdateView

from campusconnect.mixins import FormFeedbackMixin
from collection.utils import collection_summary
from .forms import CustomUserCreationForm, ProfileForm


class SignUpView(FormFeedbackMixin, CreateView):
    error_message = "Could not create your account. Please fix the errors below."
    form_class = CustomUserCreationForm
    template_name = "registration/signup.html"
    success_url = reverse_lazy("login")

    def form_valid(self, form):
        messages.success(self.request, "Account created. You can log in now.")
        return super().form_valid(form)


class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = "accounts/profile.html"

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context.update(collection_summary(self.request.user))
        return context


class ProfileUpdateView(LoginRequiredMixin, FormFeedbackMixin, UpdateView):
    """Users can only ever edit their own profile: the object is request.user."""

    form_class = ProfileForm
    template_name = "accounts/profile_edit.html"
    success_url = reverse_lazy("profile")

    def get_object(self, queryset=None):
        return self.request.user

    def form_valid(self, form):
        messages.success(self.request, "Profile updated.")
        return super().form_valid(form)


class ChangePasswordView(LoginRequiredMixin, FormFeedbackMixin, SuccessMessageMixin, PasswordChangeView):
    error_message = "Could not change your password. Please fix the errors below."
    template_name = "accounts/password_change.html"
    success_url = reverse_lazy("profile")
    success_message = "Your password was changed."


class CustomLoginView(SuccessMessageMixin, LoginView):
    template_name = "registration/login.html"

    def get_success_message(self, cleaned_data):
        return f"Welcome back, {cleaned_data.get('username')}!"