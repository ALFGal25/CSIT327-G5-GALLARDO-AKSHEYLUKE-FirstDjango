from decimal import Decimal

from django import forms

from .models import Game, Platform, WantedGame

MAX_PRICE = Decimal("1000000")


def clean_title_value(title):
    """Trim the title and squeeze repeated spaces ("Super   Mario" -> "Super Mario")."""
    return " ".join(title.split())


def clean_price_value(price):
    """Server-side price rules: not negative, not absurdly large."""
    if price is None:
        return price
    if price < 0:
        raise forms.ValidationError("Price cannot be negative.")
    if price > MAX_PRICE:
        raise forms.ValidationError("Price cannot be more than \u20b11,000,000.")
    return price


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
        widgets = {
            "price": forms.NumberInput(attrs={"step": "0.01", "min": "0"}),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    def clean_title(self):
        return clean_title_value(self.cleaned_data["title"])

    def clean_price(self):
        return clean_price_value(self.cleaned_data.get("price"))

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

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user

    def clean_title(self):
        return clean_title_value(self.cleaned_data["title"])

    def clean_expected_price(self):
        return clean_price_value(self.cleaned_data.get("expected_price"))

    def clean(self):
        cleaned = super().clean()
        title = cleaned.get("title")
        platform = cleaned.get("platform")
        if self.user is None or not title or not platform:
            return cleaned

        platform_label = dict(Platform.choices).get(platform, platform)

        if Game.objects.filter(
            owner=self.user, title__iexact=title, platform=platform
        ).exists():
            raise forms.ValidationError(
                f'You already own "{title}" on {platform_label}, '
                "so there is no need to want it."
            )

        on_list = WantedGame.objects.filter(
            owner=self.user, title__iexact=title, platform=platform
        )
        if self.instance.pk:
            on_list = on_list.exclude(pk=self.instance.pk)
        if on_list.exists():
            raise forms.ValidationError(
                f'"{title}" on {platform_label} is already on your want list.'
            )
        return cleaned