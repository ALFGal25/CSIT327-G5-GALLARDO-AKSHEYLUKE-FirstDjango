from django import forms
from django.contrib.auth.forms import UserCreationForm

from .models import CustomUser


class UniqueEmailMixin:
    """Email is optional, but if it is given no other account may use it."""

    def clean_email(self):
        email = self.cleaned_data.get("email", "").strip()
        if email:
            taken = CustomUser.objects.filter(email__iexact=email)
            if self.instance.pk:
                taken = taken.exclude(pk=self.instance.pk)
            if taken.exists():
                raise forms.ValidationError("Another account already uses this email.")
        return email


class CustomUserCreationForm(UniqueEmailMixin, UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ("username", "email", "first_name", "last_name")


class ProfileForm(UniqueEmailMixin, forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = ("first_name", "last_name", "email")