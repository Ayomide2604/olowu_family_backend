from django.contrib import admin

from .models import Task


@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = (
        "task",
        "assigned_to",
        "created_by",
        "status",
        "due_date",
        "created_at",
    )

    list_filter = (
        "status",
        "due_date",
    )

    search_fields = (
        "title",
        "description",
        "assigned_to__username",
        "created_by__username",
    )

    readonly_fields = (
        "created_by",
        "created_at",
        "updated_at",
    )