from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminOrReadOnly(BasePermission):

    def has_permission(self, request, view):

        # Check whether user is logged in
        if not request.user or not request.user.is_authenticated:
            return False

        # Admin can perform all operations
        if request.user.is_staff:
            return True

        # Normal users can only perform GET, HEAD and OPTIONS
        return request.method in SAFE_METHODS