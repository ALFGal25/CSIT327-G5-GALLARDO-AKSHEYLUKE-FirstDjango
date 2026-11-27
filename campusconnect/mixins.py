from django.contrib import messages


class FormFeedbackMixin:
    """Shows a clear error message at the top of the page when a form is rejected."""

    error_message = "Could not save. Please fix the errors below."

    def form_invalid(self, form):
        messages.error(self.request, self.error_message)
        return super().form_invalid(form)