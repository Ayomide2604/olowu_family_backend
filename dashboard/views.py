from datetime import date

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated


from accounts.models import Profile

from tasks.models import Task

from events.models import Event

from birthdays.models import Birthday
from birthdays.services import BirthdayService

from shopping.models import ShoppingList, ShoppingItem





class DashboardView(APIView):

    permission_classes = [
        IsAuthenticated
    ]


    def get(self, request):

        user = request.user



        # =========================
        # PROFILE SUMMARY
        # =========================


        profile = Profile.objects.filter(
            user=user
        ).first()



        profile_summary = {

            "id":
                user.id,


            "name":
                user.get_full_name()
                or user.username,


            "username":
                user.username,


            "email":
                user.email,


            "birthday":
                profile.date_of_birth
                if profile
                else None

        }





        # =========================
        # TASK SUMMARY
        # =========================


        tasks = Task.objects.filter(
            assigned_to=user
        )



        task_summary = {

            "total":
                tasks.count(),


            "pending":
                tasks.filter(
                    status="pending"
                ).count(),


            "completed":
                tasks.filter(
                    status="completed"
                ).count(),


            "cancelled":
                tasks.filter(
                    status="cancelled"
                ).count(),


            "overdue":
                tasks.filter(
                    due_date__lt=date.today()
                ).exclude(
                    status="completed"
                ).count()

        }





        # =========================
        # EVENT SUMMARY
        # =========================


        events = Event.objects.all()



        event_summary = {

            "total":
                events.count(),


            "upcoming":
                events.filter(
                    date__gte=date.today()
                ).count(),


            "today":
                events.filter(
                    date=date.today()
                ).count()

        }





        # =========================
        # BIRTHDAY SUMMARY
        # =========================


        birthdays = []



        # Registered user birthdays

        profiles = Profile.objects.filter(
            date_of_birth__isnull=False
        ).select_related(
            "user"
        )



        for profile in profiles:


            birthdays.append({

                "id":
                    profile.id,


                "name":
                    profile.user.get_full_name()
                    or profile.user.username,


                "type":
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





        # Manual birthdays created by users

        manual_birthdays = Birthday.objects.filter(
            created_by=user
        )



        for birthday in manual_birthdays:


            birthdays.append({

                "id":
                    birthday.id,


                "name":
                    birthday.name,


                "type":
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
                    )

            })





        birthdays.sort(
            key=lambda x: x["days_until"]
        )



        birthday_summary = {

            "next_birthday":

                birthdays[0]
                if birthdays
                else None,


            "upcoming_birthdays":

                [
                    birthday
                    for birthday in birthdays
                    if birthday["days_until"] <= 30
                ],


            "today_birthdays":

                [
                    birthday
                    for birthday in birthdays
                    if birthday["days_until"] == 0
                ],


            "total_birthdays":

                len(birthdays)

        }





        # =========================
        # SHOPPING SUMMARY
        # =========================


        shopping_items = ShoppingItem.objects.filter(
            shopping_list__created_by=user
        )



        shopping_summary = {


            "total_lists":

                ShoppingList.objects.filter(
                    created_by=user
                ).count(),



            "total_items":

                shopping_items.count(),



            "completed_items":

                shopping_items.filter(
                    is_completed=True
                ).count(),



            "pending_items":

                shopping_items.filter(
                    is_completed=False
                ).count()

        }





        # =========================
        # FINAL DASHBOARD RESPONSE
        # =========================


        return Response({

            "profile":
                profile_summary,


            "tasks":
                task_summary,


            "events":
                event_summary,


            "birthdays":
                birthday_summary,


            "shopping":
                shopping_summary

        })