from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models


class Platform(models.TextChoices):
    # Nintendo
    NES = "NES", "NES"
    SNES = "SNES", "Super Nintendo (SNES)"
    N64 = "N64", "Nintendo 64"
    GAMECUBE = "GC", "GameCube"
    WII = "WII", "Nintendo Wii"
    WIIU = "WIIU", "Nintendo Wii U"
    SWITCH = "SWITCH", "Nintendo Switch"
    SWITCH2 = "SWITCH2", "Nintendo Switch 2"
    GAMEBOY = "GB", "Game Boy"
    GBC = "GBC", "Game Boy Color"
    GBA = "GBA", "Game Boy Advance"
    NDS = "NDS", "Nintendo DS"
    N3DS = "3DS", "Nintendo 3DS"
    # Sega
    GENESIS = "GEN", "Sega Genesis / Mega Drive"
    SATURN = "SAT", "Sega Saturn"
    DREAMCAST = "DC", "Sega Dreamcast"
    # Sony
    PS1 = "PS1", "PlayStation"
    PS2 = "PS2", "PlayStation 2"
    PS3 = "PS3", "PlayStation 3"
    PS4 = "PS4", "PlayStation 4"
    PS5 = "PS5", "PlayStation 5"
    PSP = "PSP", "PSP"
    VITA = "VITA", "PlayStation Vita"
    # Microsoft
    XBOX = "XBOX", "Xbox"
    X360 = "X360", "Xbox 360"
    XONE = "XONE", "Xbox One"
    XSERIES = "XSERIES", "Xbox Series X|S"
    # Other
    ATARI = "ATARI", "Atari 2600"
    PC = "PC", "PC"
    STEAMDECK = "STEAMDECK", "Steam Deck"
    OTHER = "OTHER", "Other"


class Game(models.Model):
    """A game the collector OWNS."""

    class Condition(models.TextChoices):
        MINT = "MINT", "Mint"
        NEAR_MINT = "NEARMINT", "Near Mint"
        GOOD = "GOOD", "Good"
        FAIR = "FAIR", "Fair"
        POOR = "POOR", "Poor"

    class Completeness(models.TextChoices):
        LOOSE = "LOOSE", "Loose (cartridge/disc only)"
        CIB = "CIB", "Complete in box"
        SEALED = "SEALED", "Sealed"

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="games"
    )
    title = models.CharField(max_length=150)
    platform = models.CharField(max_length=10, choices=Platform.choices)
    condition = models.CharField(
        max_length=10, choices=Condition.choices, default=Condition.GOOD
    )
    completeness = models.CharField(
        max_length=10, choices=Completeness.choices, default=Completeness.LOOSE
    )
    price = models.DecimalField(
        "Estimated price (₱)",
        max_digits=10,
        decimal_places=2,
        default=0,
        validators=[MinValueValidator(0)],
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return f"{self.title} ({self.get_platform_display()})"


class WantedGame(models.Model):
    """A game the collector does NOT own yet."""

    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="wanted_games"
    )
    title = models.CharField(max_length=150)
    platform = models.CharField(max_length=10, choices=Platform.choices)
    expected_price = models.DecimalField(
        "Expected price (₱)",
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True,
        validators=[MinValueValidator(0)],
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return f"{self.title} ({self.get_platform_display()})"