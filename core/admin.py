from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import City, User, Building

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    def has_delete_permission(self, request, obj=None):
        # Allow deleting normal users, but block deleting admins/superusers
        if obj and (obj.is_superuser or obj.role == "admin"):
            return False
        return super().has_delete_permission(request, obj)

admin.site.register(City)
admin.site.register(Building)