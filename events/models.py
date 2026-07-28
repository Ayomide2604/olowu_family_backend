from django.conf import settings
from django.db import models


class Event(models.Model):

    title = models.CharField(
        max_length=255
    )

    description = models.TextField(
        blank=True
    )

    start_date = models.DateField()

    start_time = models.TimeField(
        null=True,
        blank=True
    )

    end_date = models.DateField(
        null=True,
        blank=True
    )

    location = models.CharField(
        max_length=255,
        blank=True
    )

    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="created_events"
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )


    def __str__(self):
        return self.title