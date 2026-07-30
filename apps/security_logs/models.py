from django.db import models
from apps.accounts.models import User
from django.utils.translation import gettext_lazy as _

class PlatformLog(models.Model):
    """Substitui `platform_logs`"""
    actor_user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    actor_username = models.CharField(max_length=50, null=True, blank=True)
    action = models.CharField(max_length=80)
    details = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = 'platform_logs'
        ordering = ['-created_at']
        verbose_name = _('Log do Sistema')
        verbose_name_plural = _('Logs do Sistema')
