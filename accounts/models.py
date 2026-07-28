from django.conf import settings
from django.db import models


class Profile(models.Model):
    class Role(models.TextChoices):
        OWNER = "owner", "Owner"
        ADULT = "adult", "Adult"
        CHILD = "child", "Child"

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile",
    )

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.ADULT,
    )

    phone_number = models.CharField(
        max_length=20,
        blank=True,
        null=True,
    )

    date_of_birth = models.DateField(
        blank=True,
        null=True,
    )

    def __str__(self):
        full_name = self.user.get_full_name()

        return (
            f"{full_name or self.user.username} "
            f"- {self.get_role_display()}"
        )