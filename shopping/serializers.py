from rest_framework import serializers

from .models import ShoppingList, ShoppingItem


class ShoppingItemSerializer(serializers.ModelSerializer):

    added_by = serializers.SerializerMethodField(
        read_only=True
    )

    class Meta:
        model = ShoppingItem

        fields = [
            "id",
            "shopping_list",
            "name",
            "quantity",
            "is_completed",
            "added_by",
            "created_at",
        ]

        read_only_fields = [
            "shopping_list",
            "added_by",
            "created_at",
        ]


    def get_added_by(self, obj):

        return {
            "id": obj.added_by.id,
            "first_name": obj.added_by.first_name,
        }

class ShoppingItemCreateSerializer(serializers.ModelSerializer):

    class Meta:
        model = ShoppingItem

        fields = [
            "shopping_list",
            "name",
            "quantity",
        ]


    def create(self, validated_data):

        user = self.context["request"].user

        return ShoppingItem.objects.create(
            added_by=user,
            **validated_data
        )

class ShoppingListSerializer(serializers.ModelSerializer):

    items = ShoppingItemSerializer(
        many=True
    )

    created_by = serializers.SerializerMethodField(
        read_only=True
    )


    class Meta:

        model = ShoppingList

        fields = [
            "id",
            "name",
            "items",
            "created_by",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "created_by",
            "created_at",
            "updated_at",
        ]


    def validate_items(self, value):

        if not value:
            raise serializers.ValidationError(
                "Shopping list must contain at least one item."
            )

        return value



    def create(self, validated_data):

        items_data = validated_data.pop(
            "items"
        )

        user = self.context["request"].user


        shopping_list = ShoppingList.objects.create(
            created_by=user,
            **validated_data
        )


        for item_data in items_data:

            ShoppingItem.objects.create(
                shopping_list=shopping_list,
                added_by=user,
                **item_data
            )


        return shopping_list



    def get_created_by(self, obj):

        return {
            "id": obj.created_by.id,
            "first_name": obj.created_by.first_name,
        }