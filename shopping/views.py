from rest_framework import viewsets

from .models import ShoppingList, ShoppingItem
from .serializers import (
    ShoppingListSerializer,
    ShoppingItemSerializer,
)

from .permissions import IsOwnerAdultOrReadOnly



class ShoppingListViewSet(viewsets.ModelViewSet):

    serializer_class = ShoppingListSerializer

    permission_classes = [
        IsOwnerAdultOrReadOnly,
    ]

    queryset = (
        ShoppingList.objects
        .select_related(
            "created_by"
        )
        .prefetch_related(
            "items"
        )
        .all()
        .order_by("-created_at")
    )



class ShoppingItemViewSet(viewsets.ModelViewSet):

    permission_classes = [
        IsOwnerAdultOrReadOnly,
    ]


    queryset = (
        ShoppingItem.objects
        .select_related(
            "shopping_list",
            "added_by"
        )
        .all()
        .order_by("-created_at")
    )


    def get_serializer_class(self):

        if self.action == "create":
            return ShoppingItemCreateSerializer

        return ShoppingItemSerializer

    serializer_class = ShoppingItemSerializer

    permission_classes = [
        IsOwnerAdultOrReadOnly,
    ]

    queryset = (
        ShoppingItem.objects
        .select_related(
            "shopping_list",
            "added_by"
        )
        .all()
        .order_by("-created_at")
    )


    def perform_create(self, serializer):

        serializer.save(
            added_by=self.request.user
        )