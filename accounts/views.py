from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView


class MeView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        user = request.user
        profile = user.profile

        return Response({
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "first_name": user.first_name,
            "last_name": user.last_name,
            "profile": {
                "id": profile.id,
                "role": profile.role,
                "role_display": profile.get_role_display(),
                "phone_number": profile.phone_number,
                "date_of_birth": profile.date_of_birth,
            },
        })