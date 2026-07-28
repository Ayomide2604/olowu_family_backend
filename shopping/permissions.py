from rest_framework.permissions import BasePermission


class IsOwnerOrAdult(BasePermission):
    """
    Owner and Adults can modify.
    Children can only view.
    """

    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False

        # Admin/superuser is owner
        if request.user.is_superuser:
            return True

        # Check profile role
        profile = getattr(
            request.user,
            "profile",
            None
        )

        if not profile:
            return False

        return profile.role in [
            "owner",
            "adult",
        ]



class IsOwnerAdultOrReadOnly(BasePermission):
    """
    Anyone authenticated can view.
    Only owner/adult can create/update/delete.
    """

    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False


        # Allow GET, HEAD, OPTIONS
        if request.method in [
            "GET",
            "HEAD",
            "OPTIONS",
        ]:
            return True


        profile = getattr(
            request.user,
            "profile",
            None
        )

        if not profile:
            return False


        return profile.role in [
            "owner",
            "adult",
        ]