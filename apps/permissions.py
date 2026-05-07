from rest_framework.permissions import SAFE_METHODS, BasePermission


class IsAuthorOrAdminOrReadOnly(BasePermission):
    def has_object_permission(self, request, view, obj):
        if not request.user.is_authenticated:
            return request.method in SAFE_METHODS
        if request.user.is_staff:
            return True
        return obj.author == request.user
