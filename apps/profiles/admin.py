from django.contrib import admin
from .models import (
    Profile, ProfileButton, ProfileSocial, ProfileWidget,
    ProfilePlugin, ProfileHorario, ProfileGroup, ProfilePinnedContent, ProfileSwitchLog
)

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'name', 'status', 'show_counters')
    search_fields = ('name', 'user__username', 'user__email')

@admin.register(ProfileButton)
class ProfileButtonAdmin(admin.ModelAdmin):
    list_display = ('user', 'label', 'url', 'is_primary', 'position')
    list_filter = ('is_primary',)

@admin.register(ProfileSocial)
class ProfileSocialAdmin(admin.ModelAdmin):
    list_display = ('user', 'instagram', 'whatsapp', 'youtube')

@admin.register(ProfileWidget)
class ProfileWidgetAdmin(admin.ModelAdmin):
    list_display = ('user', 'widget_biocard', 'widget_contadores', 'widget_sociais', 'widget_postagens')

@admin.register(ProfilePlugin)
class ProfilePluginAdmin(admin.ModelAdmin):
    list_display = ('user', 'plugin_loja', 'plugin_agenda', 'plugin_cursos', 'plugin_chat')

@admin.register(ProfileHorario)
class ProfileHorarioAdmin(admin.ModelAdmin):
    list_display = ('user', 'dia', 'is_active', 'abrir', 'fechar')

@admin.register(ProfileGroup)
class ProfileGroupAdmin(admin.ModelAdmin):
    list_display = ('user', 'tab_id', 'name')

@admin.register(ProfilePinnedContent)
class ProfilePinnedContentAdmin(admin.ModelAdmin):
    list_display = ('user', 'tab_id', 'post_id', 'created_at')

@admin.register(ProfileSwitchLog)
class ProfileSwitchLogAdmin(admin.ModelAdmin):
    list_display = ('user', 'target_user', 'ip_address', 'switched_at')
