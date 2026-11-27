from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin


class FormFeedbackMixin:
    """Shows a clear error message at the top of the page when a form is rejected."""

    error_message = "Could not save. Please fix the errors below."

    def form_invalid(self, form):
        messages.error(self.request, self.error_message)
        return super().form_invalid(form)


class StaffRequiredMixin(LoginRequiredMixin, UserPassesTestMixin):
    """Admin-only pages. Anonymous users go to login; logged-in non-staff get a 403."""

    def test_func(self):
        return self.request.user.is_staff