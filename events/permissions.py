from rest_framework.permissions import BasePermission


class EventPermission(BasePermission):

    def has_permission(self, request, view):

        user = request.user

        if not user.is_authenticated:
            return False

        role = user.profile.role

        # Anyone logged in can view
        if request.method in ["GET", "HEAD", "OPTIONS"]:
            return True

        # Only owner and adults can create/update/delete
        if role in ["owner", "adult"]:
            return True

        return False


    def has_object_permission(
        self,
        request,
        view,
        obj
    ):

        user = request.user

        role = user.profile.role

        # Read access
        if request.method in [
            "GET",
            "HEAD",
            "OPTIONS"
        ]:
            return True


        # Owner can manage everything
        if role == "owner":
            return True


        # Adult can manage own events
        if role == "adult":
            return obj.created_by == user


        return False