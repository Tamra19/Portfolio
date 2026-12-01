from decouple import config
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    """Create an initial superuser from environment variables if none exists."""

    help = "Idempotently create an initial superuser from environment variables."

    def handle(self, *args, **options):
        username = config("DJANGO_SUPERUSER_USERNAME", default="").strip()
        password = config("DJANGO_SUPERUSER_PASSWORD", default="")
        email = config("DJANGO_SUPERUSER_EMAIL", default="").strip()

        if not username or not password:
            self.stdout.write(
                "Skipping superuser creation: DJANGO_SUPERUSER_USERNAME or DJANGO_SUPERUSER_PASSWORD not set."
            )
            return

        User = get_user_model()
        if User.objects.filter(username=username).exists():
            self.stdout.write(f"Superuser '{username}' already exists. Skipping.")
            return

        User.objects.create_superuser(
            username=username,
            email=email,
            password=password,
        )
        self.stdout.write(self.style.SUCCESS(f"Superuser '{username}' created successfully."))
