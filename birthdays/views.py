from accounts.models import Profile

from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from .serializers import BirthdaySerializer
from .services import BirthdayService


class BirthdayListAPIView(generics.ListAPIView):
    """
    Returns all family members with birthdays.
    """

    serializer_class = BirthdaySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return (
            Profile.objects.select_related("user")
            .exclude(date_of_birth__isnull=True)
            .order_by("date_of_birth")
        )


class UpcomingBirthdayAPIView(generics.ListAPIView):
    """
    Returns birthdays within the next 7 days.
    """

    serializer_class = BirthdaySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        profiles = (
            Profile.objects.select_related("user")
            .exclude(date_of_birth__isnull=True)
        )

        return [
            profile
            for profile in profiles
            if BirthdayService.is_upcoming(profile.date_of_birth)
        ]


class TodayBirthdayAPIView(generics.ListAPIView):
    """
    Returns today's birthdays.
    """

    serializer_class = BirthdaySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        profiles = (
            Profile.objects.select_related("user")
            .exclude(date_of_birth__isnull=True)
        )

        return [
            profile
            for profile in profiles
            if BirthdayService.is_today(profile.date_of_birth)
        ]