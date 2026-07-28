from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import viewsets

from accounts.models import Profile

from .models import Birthday

from .serializers import (
    BirthdayCreateSerializer,
)

from .services import BirthdayService



class BirthdayView(APIView):

    permission_classes = [
        IsAuthenticated
    ]


    def get(self, request):

        birthdays = []


        # ======================
        # ALL REGISTERED USERS
        # ======================

        profiles = Profile.objects.filter(
            date_of_birth__isnull=False
        ).select_related(
            "user"
        )


        for profile in profiles:

            birthdays.append({

                "id": profile.id,

                "name":
                    profile.user.get_full_name()
                    or profile.user.username,


                "birthday_type":
                    "registered_user",


                "relationship":
                    "user",


                "date_of_birth":
                    profile.date_of_birth,


                "next_birthday":
                    BirthdayService.next_birthday(
                        profile.date_of_birth
                    ),


                "days_until":
                    BirthdayService.days_until(
                        profile.date_of_birth
                    ),


                "age_turning":
                    BirthdayService.age_turning(
                        profile.date_of_birth
                    )

            })



        # ======================
        # ALL MANUAL BIRTHDAYS
        # ======================

        contacts = Birthday.objects.all()



        for birthday in contacts:

            birthdays.append({

                "id": birthday.id,

                "name":
                    birthday.name,


                "birthday_type":
                    "manual",


                "relationship":
                    birthday.relationship,


                "date_of_birth":
                    birthday.date_of_birth,


                "next_birthday":
                    BirthdayService.next_birthday(
                        birthday.date_of_birth
                    ),


                "days_until":
                    BirthdayService.days_until(
                        birthday.date_of_birth
                    ),


                "age_turning":
                    BirthdayService.age_turning(
                        birthday.date_of_birth
                    ),


                "created_by":
                    birthday.created_by.username

            })



        # ======================
        # SORT UPCOMING FIRST
        # ======================

        birthdays.sort(
            key=lambda x: x["days_until"]
        )



        return Response({

            "upcoming_birthdays": [

                b for b in birthdays
                if b["days_until"] <= 30

            ],


            "today_birthdays": [

                b for b in birthdays
                if b["days_until"] == 0

            ],


            "all_birthdays":
                birthdays,


            "total":
                len(birthdays)

        })





class BirthdayCreateViewSet(viewsets.ModelViewSet):

    serializer_class = BirthdayCreateSerializer

    permission_classes = [
        IsAuthenticated
    ]


    def get_queryset(self):

        # Users can only edit/delete
        # birthdays they created

        return Birthday.objects.filter(
            created_by=self.request.user
        )



    def perform_create(self, serializer):

        serializer.save(
            created_by=self.request.user
        )