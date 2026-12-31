from rest_framework.permissions import BasePermission


def user_has_role(user, allowed_roles: set[str]) -> bool:
    if not user or not user.is_authenticated:
        return False
    if user.is_superuser:
        return True
    return user.role_assignments.filter(role__in=allowed_roles).exists()


class IsAdminRole(BasePermission):
    def has_permission(self, request, view) -> bool:
        return user_has_role(request.user, {"ADMIN"})


class IsContentEditorOrAdmin(BasePermission):
    def has_permission(self, request, view) -> bool:
        return user_has_role(request.user, {"CONTENT_EDITOR", "ADMIN"})
