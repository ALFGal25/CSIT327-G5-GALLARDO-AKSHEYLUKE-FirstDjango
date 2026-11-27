from django import forms

from .models import Game, Platform, WantedGame


class GameForm(forms.ModelForm):
    # Hidden until a duplicate is found; then it becomes a checkbox the user must tick.
    allow_duplicate = forms.BooleanField(
        required=False,
        label="Add it anyway (I own another copy)",
        widget=forms.HiddenInput,
    )

    class Meta:
        model = Game
        fields = ["title", "platform", "condition", "completeness", "price"]
        widgets = {"price": forms.NumberInput(attrs={"step": "0.01", "min": "0"})}

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    def clean_title(self):
        return self.cleaned_data["title"].strip()

    def clean(self):
        cleaned = super().clean()
        title = cleaned.get("title")
        platform = cleaned.get("platform")
        if self.user is None or not title or not platform:
            return cleaned

        duplicates = Game.objects.filter(
            owner=self.user, title__iexact=title, platform=platform
        )
        if self.instance.pk:
            duplicates = duplicates.exclude(pk=self.instance.pk)

        if duplicates.exists() and not cleaned.get("allow_duplicate"):
            platform_label = dict(Platform.choices).get(platform, platform)
            self.fields["allow_duplicate"].widget = forms.CheckboxInput()
            raise forms.ValidationError(
                f'You already own "{title}" on {platform_label}. '
                'Tick "Add it anyway" below if this is a second copy.'
            )
        return cleaned


class WantedGameForm(forms.ModelForm):
    class Meta:
        model = WantedGame
        fields = ["title", "platform", "expected_price"]
        widgets = {
            "expected_price": forms.NumberInput(
                attrs={"step": "0.01", "min": "0"}
            ),
        }

    def clean_title(self):
        return self.cleaned_data["title"].strip()