from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Event
from .serializers import EventSerializer


class EventViewSet(viewsets.ModelViewSet):

    serializer_class = EventSerializer

    permission_classes = [
        IsAuthenticated
    ]

    queryset = (
        Event.objects
        .select_related("created_by")
        .all()
        .order_by("-date")
    )


    def perform_create(self, serializer):

        serializer.save(
            created_by=self.request.user
        )