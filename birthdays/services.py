from datetime import date


class BirthdayService:

    @staticmethod
    def next_birthday(dob):
        today = date.today()

        birthday = dob.replace(year=today.year)

        if birthday < today:
            birthday = birthday.replace(year=today.year + 1)

        return birthday

    @staticmethod
    def days_until(dob):
        return (
            BirthdayService.next_birthday(dob)
            - date.today()
        ).days

    @staticmethod
    def age_turning(dob):
        return (
            BirthdayService.next_birthday(dob).year
            - dob.year
        )

    @staticmethod
    def is_today(dob):
        today = date.today()

        return (
            dob.month == today.month
            and dob.day == today.day
        )

    @staticmethod
    def is_upcoming(dob, days=7):
        return BirthdayService.days_until(dob) <= days