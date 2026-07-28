from rest_framework import serializers

from .models import Birthday
from .services import BirthdayService



class BirthdaySerializer(serializers.Serializer):

    id = serializers.IntegerField()

    name = serializers.CharField()

    birthday_type = serializers.CharField()

    relationship = serializers.CharField(
        required=False
    )

    date_of_birth = serializers.DateField()

    next_birthday = serializers.DateField()

    days_until = serializers.IntegerField()

    age_turning = serializers.IntegerField()



class BirthdayCreateSerializer(
    serializers.ModelSerializer
):

    class Meta:

        model = Birthday

        fields = [
            "id",
            "name",
            "relationship",
            "date_of_birth",
            "notes",
        ]