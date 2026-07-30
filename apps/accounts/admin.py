from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, SubprofileAdminAccess, SubprofileModeratorAccess, SubprofileTransferRequest

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'plan_status', 'is_subprofile', 'is_admin', 'is_banned', 'date_joined')
    list_filter = ('plan_status', 'is_subprofile', 'is_admin', 'is_banned')
    search_fields = ('username', 'email')
    ordering = ('-date_joined',)
    fieldsets = BaseUserAdmin.fieldsets + (
        ('MuraForte Plan & Subprofile Info', {
            'fields': ('is_subprofile', 'parent_user', 'is_admin', 'is_banned', 'plan_status', 'plan_expires_at', 'email_verified')
        }),
    )

@admin.register(SubprofileAdminAccess)
class SubprofileAdminAccessAdmin(admin.ModelAdmin):
    list_display = ('admin_user', 'subprofile_user', 'created_at')

@admin.register(SubprofileModeratorAccess)
class SubprofileModeratorAccessAdmin(admin.ModelAdmin):
    list_display = ('moderator_user', 'subprofile_user', 'created_at')

@admin.register(SubprofileTransferRequest)
class SubprofileTransferRequestAdmin(admin.ModelAdmin):
    list_display = ('subprofile_user', 'from_user', 'target_user', 'status', 'created_at')
