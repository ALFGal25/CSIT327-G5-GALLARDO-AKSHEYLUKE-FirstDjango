import os
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand

from collection.models import Game, WantedGame

User = get_user_model()

DEMO_GAMES = [
    ("Super Mario World", "SNES", "NEARMINT", "CIB", "2500.00"),
    ("The Legend of Zelda: Ocarina of Time", "N64", "GOOD", "LOOSE", "1800.00"),
    ("Sonic the Hedgehog 2", "GEN", "GOOD", "CIB", "1200.00"),
    ("Final Fantasy VII", "PS1", "FAIR", "LOOSE", "900.00"),
    ("Pokemon Emerald", "GBA", "GOOD", "LOOSE", "3500.00"),
    ("God of War", "PS2", "MINT", "SEALED", "2200.00"),
]
DEMO_WANTS = [
    ("Chrono Trigger", "SNES", "6000.00"),
    ("Metroid Prime", "GC", "2500.00"),
    ("Castlevania: Symphony of the Night", "PS1", None),
]


class Command(BaseCommand):
    help = "Create the demo accounts and sample data. Safe to run many times."

    def handle(self, *args, **options):
        admin_pw = os.environ.get("DEMO_ADMIN_PASSWORD", "admin123")
        user_pw = os.environ.get("DEMO_USER_PASSWORD", "Testing2005")

        admin, created = User.objects.get_or_create(
            username="superadmin",
            defaults={"is_staff": True, "is_superuser": True, "email": "admin@example.com"},
        )
        if created:
            admin.set_password(admin_pw)
            admin.save()

        demo, created = User.objects.get_or_create(
            username="testuser",
            defaults={"first_name": "Test", "last_name": "Collector", "email": "testuser@example.com"},
        )
        if created:
            demo.set_password(user_pw)
            demo.save()

        if not Game.objects.filter(owner=demo).exists():
            for title, platform, cond, comp, price in DEMO_GAMES:
                Game.objects.create(owner=demo, title=title, platform=platform,
                                    condition=cond, completeness=comp, price=Decimal(price))
        if not WantedGame.objects.filter(owner=demo).exists():
            for title, platform, price in DEMO_WANTS:
                WantedGame.objects.create(owner=demo, title=title, platform=platform,
                                          expected_price=Decimal(price) if price else None)
        self.stdout.write(self.style.SUCCESS("Demo accounts and sample data are ready."))
