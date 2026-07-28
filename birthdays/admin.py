from django.contrib import admin

from .models import Birthday



@admin.register(Birthday)
class BirthdayAdmin(admin.ModelAdmin):

    list_display = (
        "name",
        "relationship",
        "date_of_birth",
        "created_by",
        "created_at",
    )


    search_fields = (
        "name",
        "created_by__username",
    )


    list_filter = (
        "relationship",
        "created_at",
    )


    readonly_fields = (
        "created_by",
        "created_at",
        "updated_at",
    )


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