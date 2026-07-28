from rest_framework.permissions import BasePermission


class TaskPermission(BasePermission):

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        role = request.user.profile.role

        # Everyone can view tasks
        if request.method in ["GET", "HEAD", "OPTIONS"]:
            return True

        # Owner and Adult can create/edit/delete tasks
        if role in [
            "owner",
            "adult",
        ]:
            return True

        # Children cannot create/edit/delete tasks
        return False

    def has_object_permission(self, request, view, obj):

        # Everyone can view tasks
        if request.method in ["GET", "HEAD", "OPTIONS"]:
            return True

        role = request.user.profile.role

        # Owner and Adult can modify tasks
        if role in [
            "owner",
            "adult",
        ]:
            return True

        # Child can mark their own assigned task as completed
        if (
            role == "child"
            and obj.assigned_to == request.user
            and request.method == "PATCH"
        ):
            return True

        return False