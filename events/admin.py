from django.contrib import admin

from .models import Event


@admin.register(Event)
class EventAdmin(admin.ModelAdmin):

    list_display = [
        "title",
        "date",
        "time",
        "created_by",
        "created_at",
    ]

    search_fields = [
        "title",
        "location",
        "description",
    ]

    list_filter = [
        "date",
        "created_at",
    ]

    readonly_fields = [
        "created_by",
        "created_at",
        "updated_at",
    ]


    def save_model(
        self,
        request,
        obj,
        form,
        change
    ):

        if not obj.created_by_id:
            obj.created_by = request.user

        super().save_model(
            request,
            obj,
            form,
            change
        )