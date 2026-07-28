from django.contrib import admin

from .models import ShoppingList, ShoppingItem


class ShoppingItemInline(admin.TabularInline):
    model = ShoppingItem
    extra = 1
    exclude = (
        "added_by",
    )


@admin.register(ShoppingList)
class ShoppingListAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "created_by",
        "created_at",
    )

    exclude = (
        "created_by",
    )

    inlines = [
        ShoppingItemInline
    ]

    def save_model(self, request, obj, form, change):
        if not obj.created_by_id:
            obj.created_by = request.user

        super().save_model(
            request,
            obj,
            form,
            change
        )


@admin.register(ShoppingItem)
class ShoppingItemAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "shopping_list",
        "is_completed",
        "added_by",
    )

    exclude = (
        "added_by",
    )


    def save_model(self, request, obj, form, change):

        if not obj.added_by_id:
            obj.added_by = request.user

        super().save_model(
            request,
            obj,
            form,
            change
        )