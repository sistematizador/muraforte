from django.contrib import admin
from .models import PlatformLog

@admin.register(PlatformLog)
class PlatformLogAdmin(admin.ModelAdmin):
    list_display = ('actor_username', 'action', 'created_at')
    search_fields = ('action', 'actor_username', 'details')
