from rest_framework import serializers

from accounts.models import Profile
from .services import BirthdayService


class BirthdaySerializer(serializers.ModelSerializer):
    full_name = serializers.SerializerMethodField()
    next_birthday = serializers.SerializerMethodField()
    days_until = serializers.SerializerMethodField()
    age_turning = serializers.SerializerMethodField()

    class Meta:
        model = Profile

        fields = (
            "id",
            "full_name",
            "date_of_birth",
            "next_birthday",
            "days_until",
            "age_turning",
        )

    def get_full_name(self, obj):
        return obj.user.get_full_name() or obj.user.username

    def get_next_birthday(self, obj):
        return BirthdayService.next_birthday(obj.date_of_birth)

    def get_days_until(self, obj):
        return BirthdayService.days_until(obj.date_of_birth)

    def get_age_turning(self, obj):
        return BirthdayService.age_turning(obj.date_of_birth)