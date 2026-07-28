from datetime import date



class BirthdayService:


    @staticmethod
    def next_birthday(dob):

        today = date.today()

        birthday = dob.replace(
            year=today.year
        )

        if birthday < today:

            birthday = birthday.replace(
                year=today.year + 1
            )

        return birthday



    @staticmethod
    def days_until(dob):

        return (
            BirthdayService.next_birthday(dob)
            -
            date.today()
        ).days



    @staticmethod
    def age_turning(dob):

        return (
            BirthdayService.next_birthday(dob).year
            -
            dob.year
        )