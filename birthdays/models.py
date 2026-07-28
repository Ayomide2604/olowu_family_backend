from django.conf import settings
from django.db import models


class Birthday(models.Model):

    class Relationship(models.TextChoices):

        FAMILY = "family", "Family"
        FRIEND = "friend", "Friend"
        OTHER = "other", "Other"


    name = models.CharField(
        max_length=255
    )


    date_of_birth = models.DateField()


    relationship = models.CharField(
        max_length=20,
        choices=Relationship.choices,
        default=Relationship.FAMILY
    )


    notes = models.TextField(
        blank=True
    )


    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="birthdays_added"
    )


    created_at = models.DateTimeField(
        auto_now_add=True
    )


    updated_at = models.DateTimeField(
        auto_now=True
    )


    def __str__(self):
        return self.name