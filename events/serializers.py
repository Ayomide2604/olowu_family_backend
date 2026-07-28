from rest_framework import serializers

from .models import Event


class EventSerializer(serializers.ModelSerializer):

    created_by = serializers.SerializerMethodField(
        read_only=True
    )


    class Meta:

        model = Event

        fields = [
            "id",
            "title",
            "location",
            "description",
            "date",
            "time",
            "created_by",
            "created_at",
            "updated_at",
        ]

        read_only_fields = [
            "created_by",
            "created_at",
            "updated_at",
        ]


    def get_created_by(self, obj):

        return {
            "id": obj.created_by.id,
            "username": obj.created_by.username,
            "name": (
                obj.created_by.get_full_name()
                or obj.created_by.username
            )
        }