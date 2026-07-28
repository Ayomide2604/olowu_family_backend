from rest_framework import serializers

from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    assigned_to_name = serializers.SerializerMethodField(
        read_only=True,
    )

    created_by_name = serializers.SerializerMethodField(
        read_only=True,
    )

    class Meta:
        model = Task

        fields = [
            "id",
            "task",
            "assigned_to",
            "assigned_to_name",
            "created_by",
            "created_by_name",
            "due_date",
            "status",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "id",
            "created_by",
            "created_by_name",
            "created_at",
            "updated_at",
        ]

    def get_assigned_to_name(self, obj):
        if not obj.assigned_to:
            return None

        return obj.assigned_to.get_full_name() or obj.assigned_to.username

    def get_created_by_name(self, obj):
        return (
            obj.created_by.get_full_name()
            or obj.created_by.username
        )