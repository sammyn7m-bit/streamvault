
from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsPlatformAdminOrReadOnly(BasePermission):
    """
    Allow everyone to view content.
    Only platform admins can modify content.
    """

    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True

        return (
            request.user
            and request.user.is_authenticated
            and request.user.is_staff
        )

