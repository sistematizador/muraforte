from django.contrib import admin
from .models import UserAiDailyUsage

@admin.register(UserAiDailyUsage)
class UserAiDailyUsageAdmin(admin.ModelAdmin):
    list_display = ('user', 'usage_day', 'used_count', 'updated_at')
