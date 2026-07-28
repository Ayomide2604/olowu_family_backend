from rest_framework import status, viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Task
from .permissions import TaskPermission
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.select_related(
        "assigned_to",
        "created_by",
    ).all()

    serializer_class = TaskSerializer

    permission_classes = [
        IsAuthenticated,
        TaskPermission,
    ]

    def perform_create(self, serializer):
        serializer.save(
            created_by=self.request.user,
        )

    def partial_update(self, request, *args, **kwargs):
        task = self.get_object()

        # Children can only update the status
        if request.user.profile.role == "child":
            if task.assigned_to != request.user:
                return Response(
                    {
                        "detail": (
                            "You can only update tasks "
                            "assigned to you."
                        )
                    },
                    status=status.HTTP_403_FORBIDDEN,
                )

            allowed_fields = {"status"}

            submitted_fields = set(request.data.keys())

            if not submitted_fields.issubset(
                allowed_fields
            ):
                return Response(
                    {
                        "detail": (
                            "You can only update "
                            "the task status."
                        )
                    },
                    status=status.HTTP_403_FORBIDDEN,
                )

        return super().partial_update(
            request,
            *args,
            **kwargs,
        )