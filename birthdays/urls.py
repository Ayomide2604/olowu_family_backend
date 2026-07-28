from django.urls import path

from .views import (
    BirthdayListAPIView,
    UpcomingBirthdayAPIView,
    TodayBirthdayAPIView,
)

urlpatterns = [
    path(
        "",
        BirthdayListAPIView.as_view(),
        name="birthday-list",
    ),
    path(
        "upcoming/",
        UpcomingBirthdayAPIView.as_view(),
        name="birthday-upcoming",
    ),
    path(
        "today/",
        TodayBirthdayAPIView.as_view(),
        name="birthday-today",
    ),
]