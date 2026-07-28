from django.urls import path, include

from rest_framework.routers import DefaultRouter

from .views import (
    ShoppingListViewSet,
    ShoppingItemViewSet,
)


router = DefaultRouter()

router.register(
    "",
    ShoppingListViewSet,
    basename="shopping-list"
)

router.register(
    "items",
    ShoppingItemViewSet,
    basename="shopping-item"
)


urlpatterns = [
    path(
        "",
        include(router.urls)
    ),
]