from django.db import models
from apps.accounts.models import User
from django.utils.translation import gettext_lazy as _

class UserAiDailyUsage(models.Model):
    """Substitui `user_ai_daily_usage`"""
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    usage_day = models.CharField(max_length=10) # YYYY-MM-DD
    used_count = models.IntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'user_ai_daily_usage'
        unique_together = ('user', 'usage_day')
        verbose_name = _('Uso Diário de IA')
        verbose_name_plural = _('Usos Diários de IA')
