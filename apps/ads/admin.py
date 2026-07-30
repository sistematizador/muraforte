from django.contrib import admin
from .models import PlatformAd

@admin.register(PlatformAd)
class PlatformAdAdmin(admin.ModelAdmin):
    list_display = ('title', 'position', 'is_active')
    list_filter = ('position', 'is_active')
