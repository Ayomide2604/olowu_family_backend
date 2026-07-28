from django.urls import path, include

from rest_framework.routers import DefaultRouter

from .views import (
    BirthdayView,
    BirthdayCreateViewSet,
)


router = DefaultRouter()


router.register(
    "manage",
    BirthdayCreateViewSet,
    basename="birthday"
)


urlpatterns = [

    path(
        "",
        BirthdayView.as_view()
    ),

    path(
        "",
        include(router.urls)
    ),

]