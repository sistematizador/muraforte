from django.contrib import admin
from .models import AnalyticsDaily, AnalyticsRealtime, ContentView

@admin.register(AnalyticsDaily)
class AnalyticsDailyAdmin(admin.ModelAdmin):
    list_display = ('user', 'metric_name', 'metric_value', 'day_date')

@admin.register(AnalyticsRealtime)
class AnalyticsRealtimeAdmin(admin.ModelAdmin):
    list_display = ('user', 'metric_name', 'metric_value', 'recorded_at')

@admin.register(ContentView)
class ContentViewAdmin(admin.ModelAdmin):
    list_display = ('post', 'user', 'viewed_at')
